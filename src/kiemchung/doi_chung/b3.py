"""B3 (Bước 30): mô hình ba nhãn tiếng Việt đã huấn luyện của SemViQA [7] trên cặp tuyên bố và bằng chứng.

Đầu vào là chữ tuyên bố và top-k đoạn do đúng hàm truy hồi của B2 (truy_hoi.lay_doan, k=5, tách am_tiet) trả về, để đúng
quy tắc công bằng 1 (T6.2). Chỉ dùng bộ phân loại ba nhãn (bước TVC của gói semviqa), không dùng bước rút bằng chứng QATC:
bằng chứng là các đoạn truy hồi chung.

Ánh xạ nhãn (T6.1): Supported -> DUNG, Refuted -> SAI, NEI -> CHUA_DU; B3 không bao giờ ra LECH.
Thứ tự nhãn của đầu ra mô hình là (NEI, Supported, Refuted), lấy từ semviqa/pipeline.py: ["NEI", "SUPPORTED", "REFUTED"][pred].

Hai cách đưa bằng chứng, cố định trước khi xem kết quả:
- ghep: nối các đoạn theo thứ tự hạng thành một ngữ cảnh, tokenizer cắt phần bằng chứng (only_second) theo độ dài tối đa;
- tung_doan: chấm từng đoạn riêng. Nếu có đoạn mà nhãn xác suất cao nhất là Supported hoặc Refuted, lấy nhãn của đoạn có
  max(P(Supported), P(Refuted)) lớn nhất; nếu mọi đoạn đều là NEI thì ra NEI (lấy đoạn có P(NEI) lớn nhất làm đoạn đại diện).

torch và transformers chỉ nạp khi tạo MoHinhB3, để phần logic thuần (ánh xạ, gộp, cắt) test được mà không cần chúng.
"""
from .. import truy_hoi as th

THU_TU_NHAN = ("NEI", "SUPPORTED", "REFUTED")  # chỉ số đầu ra 0, 1, 2 của mô hình
ANH_XA_NHAN = {"NEI": "CHUA_DU", "SUPPORTED": "DUNG", "REFUTED": "SAI"}
CACH_DUA = ("ghep", "tung_doan")
MO_HINH = ("SemViQA/tc-xlmr-viwikifc", "SemViQA/tc-xlmr-isedsc01", "SemViQA/tc-infoxlm-viwikifc", "SemViQA/tc-infoxlm-isedsc01")
DO_DAI_TOI_DA = 256  # max_length trong semviqa/tvc/tvc_eval.py (classify_claim)


def xac_suat_ba_nhan(vec):
    """{DUNG, SAI, CHUA_DU: xác suất} từ véc-tơ ba xác suất theo THU_TU_NHAN."""
    if len(vec) != len(THU_TU_NHAN):
        raise ValueError(f"cần {len(THU_TU_NHAN)} xác suất, nhận {len(vec)}")
    return {ANH_XA_NHAN[n]: float(p) for n, p in zip(THU_TU_NHAN, vec)}


def nhan_cao_nhat(xs):
    """Nhãn có xác suất cao nhất của {DUNG, SAI, CHUA_DU: p}; hòa thì ưu tiên CHUA_DU rồi DUNG (thứ tự đầu ra của mô hình, argmax)."""
    return max(("CHUA_DU", "DUNG", "SAI"), key=lambda n: xs[n])


def ghep_doan(doan):
    """Nối văn bản các đoạn theo thứ tự hạng."""
    if not doan:
        raise ValueError("không có đoạn nào để đưa vào mô hình")
    return "\n".join(chu for _, chu in doan)


def gop_tung_doan(ds_xs):
    """(chỉ số đoạn đại diện, nhãn) từ danh sách xác suất từng đoạn theo thứ tự hạng.

    Có đoạn mà nhãn cao nhất là DUNG hoặc SAI: lấy đoạn có max(P(DUNG), P(SAI)) lớn nhất (hòa lấy đoạn hạng trên).
    Mọi đoạn đều là CHUA_DU: nhãn CHUA_DU, đoạn đại diện là đoạn có P(CHUA_DU) lớn nhất."""
    if not ds_xs:
        raise ValueError("không có đoạn nào để gộp")
    co = [i for i, xs in enumerate(ds_xs) if nhan_cao_nhat(xs) != "CHUA_DU"]
    if not co:
        i = max(range(len(ds_xs)), key=lambda j: ds_xs[j]["CHUA_DU"])
        return i, "CHUA_DU"
    i = max(co, key=lambda j: max(ds_xs[j]["DUNG"], ds_xs[j]["SAI"]))
    return i, nhan_cao_nhat(ds_xs[i])


def so_token_bi_cat(so_token_day_du, toi_da=DO_DAI_TOI_DA):
    """Số token vượt độ dài tối đa (0 nếu vừa)."""
    return max(0, so_token_day_du - toi_da)


def danh_gia_mot(mo_hinh, tuyen_bo, doan, cach):
    """Kết quả B3 cho một tuyên bố: dict nhan, xac_suat, ... `mo_hinh` có du_doan(tuyen_bo, ngu_canh) -> (véc-tơ ba xác suất, số token bị cắt)."""
    if cach not in CACH_DUA:
        raise ValueError(f"cách đưa bằng chứng không hợp lệ: {cach!r} (chọn {', '.join(CACH_DUA)})")
    if cach == "ghep":
        vec, cat = mo_hinh.du_doan(tuyen_bo, ghep_doan(doan))
        xs = xac_suat_ba_nhan(vec)
        return {"nhan": nhan_cao_nhat(xs), "xac_suat": xs, "ma_doan_dung": [ma for ma, _ in doan], "so_token_cat": int(cat)}
    ds_xs, ds_cat = [], []
    for _, chu in doan:
        vec, cat = mo_hinh.du_doan(tuyen_bo, chu)
        ds_xs.append(xac_suat_ba_nhan(vec))
        ds_cat.append(int(cat))
    i, nhan = gop_tung_doan(ds_xs)
    return {"nhan": nhan, "xac_suat": ds_xs[i], "ma_doan_dung": [doan[i][0]], "so_token_cat": sum(ds_cat),
            "xac_suat_tung_doan": ds_xs, "so_token_cat_tung_doan": ds_cat}


def chay_mot(mo_hinh, ten_mo_hinh, tuyen_bo, ma_mau, cach, k=5, cach_tach="am_tiet", thu_muc_nguon=th.THU_MUC_NGUON):
    """Chạy B3 trên chữ tuyên bố và top-k đoạn của đúng mẫu, cùng hàm truy hồi và cách tách với B2.chay_mot."""
    doan = th.lay_doan(ma_mau, tuyen_bo, k, cach_tach, thu_muc_nguon)
    kq = danh_gia_mot(mo_hinh, tuyen_bo, doan, cach)
    kq.update(ma_mau=ma_mau, tuyen_bo=tuyen_bo, k=k, cach_tach=cach_tach, cach=cach, mo_hinh=ten_mo_hinh,
              ma_doan=[ma for ma, _ in doan])
    return kq


class MoHinhB3:
    """Nạp một mô hình tc của SemViQA (CPU) và trả xác suất ba nhãn cho một cặp (tuyên bố, ngữ cảnh)."""

    def __init__(self, ten, do_dai_toi_da=DO_DAI_TOI_DA):
        import torch
        from transformers import AutoConfig, AutoModel, AutoTokenizer
        from semviqa.tvc.model import ClaimModelForClassification
        self.torch = torch
        self.ten = ten
        self.do_dai = do_dai_toi_da
        try:
            self.tokenizer = AutoTokenizer.from_pretrained(ten)
        except ValueError:
            # tc-infoxlm-viwikifc thiếu tokenizer_config.json nên AutoTokenizer đọc config.json (model_type claim_verification) và
            # không nhận ra. InfoXLM dùng chung bộ tách từ với XLM-R (sentencepiece.bpe.model, tokenizer.json) nên nạp thẳng lớp này.
            from transformers import XLMRobertaTokenizerFast
            self.tokenizer = XLMRobertaTokenizerFast.from_pretrained(ten)
        # ClaimModelForClassification.__init__ gọi AutoModel.from_pretrained(config.model_name) để dựng thân mô hình rồi mới nạp
        # trọng số đã tinh chỉnh đè lên. Dựng thân từ config (không tải trọng số gốc 2,2 GB), vì mọi trọng số đều có trong tệp của
        # SemViQA; thiếu khóa thì báo lỗi bên dưới.
        goc = AutoModel.__dict__.get("from_pretrained")  # thường là None: phương thức kế thừa từ lớp cha
        AutoModel.from_pretrained = staticmethod(lambda ten_goc, *a, **kw: AutoModel.from_config(AutoConfig.from_pretrained(ten_goc)))
        try:
            self.model, info = ClaimModelForClassification.from_pretrained(ten, output_loading_info=True)
        finally:
            if goc is None:
                del AutoModel.from_pretrained
            else:
                AutoModel.from_pretrained = goc
        self.thong_tin_nap = {"missing": list(info["missing_keys"]), "unexpected": list(info["unexpected_keys"])}
        if info["missing_keys"]:
            raise RuntimeError(f"{ten}: thiếu trọng số khi nạp: {info['missing_keys'][:5]}")
        self.model.eval()

    def du_doan(self, tuyen_bo, ngu_canh):
        """(véc-tơ xác suất theo THU_TU_NHAN, số token phần ngữ cảnh bị cắt); như classify_claim của semviqa nhưng không đệm tới max_length."""
        day_du = self.tokenizer(tuyen_bo, ngu_canh, add_special_tokens=True, return_attention_mask=False, return_token_type_ids=False)
        cat = so_token_bi_cat(len(day_du["input_ids"]), self.do_dai)
        ma = self.tokenizer(tuyen_bo, ngu_canh, truncation="only_second", add_special_tokens=True, max_length=self.do_dai,
                            return_attention_mask=True, return_token_type_ids=False, return_tensors="pt")
        with self.torch.no_grad():
            logits = self.model(input_ids=ma["input_ids"], attention_mask=ma["attention_mask"])["logits"]
        return self.torch.softmax(logits, dim=1)[0].tolist(), cat
