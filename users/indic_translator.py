from transformers import AutoModelForSeq2SeqLM, AutoTokenizer

# 🔥 Load model (first time slow untundi)
model_name = "ai4bharat/indictrans2-en-indic-1B"

tokenizer = AutoTokenizer.from_pretrained(model_name, trust_remote_code=True)
model = AutoModelForSeq2SeqLM.from_pretrained(model_name, trust_remote_code=True)

# -----------------------------
# Language Code Mapping
# -----------------------------
LANG_MAP = {
    "Hindi": "hin_Deva",
    "Telugu": "tel_Telu",
    "Tamil": "tam_Taml",
    "Kannada": "kan_Knda",
    "Malayalam": "mal_Mlym",
    "Bengali": "ben_Beng",
    "Gujarati": "guj_Gujr"
}

# -----------------------------
# Translate Function
# -----------------------------
def translate_indic(text, target_lang):

    tgt_lang = LANG_MAP.get(target_lang, "hin_Deva")

    inputs = tokenizer(
        text,
        return_tensors="pt",
        padding=True,
        truncation=True
    )

    outputs = model.generate(**inputs, max_length=512)

    translated = tokenizer.decode(outputs[0], skip_special_tokens=True)

    return translated