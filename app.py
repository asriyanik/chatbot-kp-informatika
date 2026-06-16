# -*- coding: utf-8 -*-
"""
Chatbot Kerja Praktik (KP) - Program Studi Teknik Informatika UMMI
Final Project: LLM-Based Tools and Gemini API Integration for Data Scientists

Aplikasi web chatbot berbasis Streamlit + Google Gemini API.
Pendekatan: pengetahuan ketentuan KP ditanamkan langsung ke system prompt
(prompt sederhana, tanpa RAG), dengan memory percakapan.
"""

import streamlit as st
from google import genai
from google.genai import types

from knowledge_base import SYSTEM_PROMPT, CONTOH_PERTANYAAN

# --------------------------------------------------------------------------- #
# Konfigurasi halaman
# --------------------------------------------------------------------------- #
st.set_page_config(
    page_title="ASKP - Asisten Kerja Praktik TI UMMI",
    page_icon="🎓",
    layout="centered",
    initial_sidebar_state="expanded",
)

# Model & parameter generasi (sesuai materi: temperature, top_p, max_output_tokens)
MODEL_NAME = "gemini-2.5-flash"
TEMPERATURE = 0.3          # rendah -> jawaban konsisten & tidak mengarang
TOP_P = 0.95
MAX_OUTPUT_TOKENS = 1024


# --------------------------------------------------------------------------- #
# Inisialisasi Gemini client (di-cache agar tidak dibuat ulang tiap rerun)
# --------------------------------------------------------------------------- #
@st.cache_resource(show_spinner=False)
def get_client(api_key: str) -> genai.Client:
    return genai.Client(api_key=api_key)


def ambil_api_key() -> str | None:
    """Ambil API key dari st.secrets atau input sidebar."""
    # 1) Prioritas: Streamlit secrets (untuk deploy ke Streamlit Cloud)
    if "GEMINI_API_KEY" in st.secrets:
        return st.secrets["GEMINI_API_KEY"]
    # 2) Alternatif: input manual di sidebar (untuk uji coba lokal)
    return st.session_state.get("api_key_input") or None


def buat_contents(messages: list[dict]) -> list[types.Content]:
    """Ubah riwayat percakapan menjadi format contents Gemini (memory)."""
    contents = []
    for msg in messages:
        role = "user" if msg["role"] == "user" else "model"
        contents.append(
            types.Content(role=role, parts=[types.Part.from_text(text=msg["content"])])
        )
    return contents


def minta_jawaban(client: genai.Client, messages: list[dict]) -> str:
    """Kirim percakapan ke Gemini dan kembalikan teks jawaban."""
    response = client.models.generate_content(
        model=MODEL_NAME,
        contents=buat_contents(messages),
        config=types.GenerateContentConfig(
            system_instruction=SYSTEM_PROMPT,
            temperature=TEMPERATURE,
            top_p=TOP_P,
            max_output_tokens=MAX_OUTPUT_TOKENS,
        ),
    )
    return response.text


# --------------------------------------------------------------------------- #
# State percakapan
# --------------------------------------------------------------------------- #
SAPAAN_AWAL = (
    "Halo! 👋 Saya **ASKP**, Asisten Kerja Praktik Program Studi Teknik "
    "Informatika UMMI. Saya siap membantu menjawab pertanyaan seputar "
    "pelaksanaan Kerja Praktik (syarat, alur, bimbingan, laporan, sidang, "
    "penilaian, dan lainnya).\n\nSilakan ajukan pertanyaan, atau pilih salah "
    "satu contoh pertanyaan di bawah. 🙂"
)

if "messages" not in st.session_state:
    st.session_state.messages = []
if "pending_prompt" not in st.session_state:
    st.session_state.pending_prompt = None


# --------------------------------------------------------------------------- #
# Sidebar
# --------------------------------------------------------------------------- #
with st.sidebar:
    st.title("🎓 ASKP")
    st.caption("Asisten Kerja Praktik\nTeknik Informatika - UMMI")
    st.divider()

    if "GEMINI_API_KEY" not in st.secrets:
        st.text_input(
            "🔑 Gemini API Key",
            type="password",
            key="api_key_input",
            help="Dapatkan API key gratis di https://aistudio.google.com/app/apikey",
        )
        st.caption(
            "Saat di-deploy, API key sebaiknya disimpan di **Secrets** "
            "Streamlit, bukan diketik di sini."
        )
        st.divider()

    st.subheader("💡 Contoh Pertanyaan")
    for contoh in CONTOH_PERTANYAAN:
        if st.button(contoh, key=f"btn_{contoh}", use_container_width=True):
            st.session_state.pending_prompt = contoh

    st.divider()
    if st.button("🗑️ Hapus Riwayat Chat", use_container_width=True):
        st.session_state.messages = []
        st.session_state.pending_prompt = None
        st.rerun()

    st.divider()
    st.caption(
        "Chatbot ini menjawab berdasarkan Buku Panduan Kerja Praktik resmi "
        "Prodi Teknik Informatika UMMI. Untuk hal yang tidak tercantum, "
        "hubungi Koordinator KP atau buka https://e-kp.ummi.ac.id/"
    )


# --------------------------------------------------------------------------- #
# Area utama
# --------------------------------------------------------------------------- #
st.title("Asisten Kerja Praktik 🤖")
st.caption("Program Studi Teknik Informatika - Universitas Muhammadiyah Sukabumi")

# Sapaan awal (hanya tampilan, tidak masuk memory)
if not st.session_state.messages:
    with st.chat_message("assistant", avatar="🎓"):
        st.markdown(SAPAAN_AWAL)

# Tampilkan riwayat percakapan
for msg in st.session_state.messages:
    avatar = "🧑‍🎓" if msg["role"] == "user" else "🎓"
    with st.chat_message(msg["role"], avatar=avatar):
        st.markdown(msg["content"])

# Ambil input: dari kotak chat atau dari tombol contoh pertanyaan
prompt = st.chat_input("Tanyakan sesuatu tentang Kerja Praktik...")
if st.session_state.pending_prompt:
    prompt = st.session_state.pending_prompt
    st.session_state.pending_prompt = None

# --------------------------------------------------------------------------- #
# Proses pertanyaan
# --------------------------------------------------------------------------- #
if prompt:
    api_key = ambil_api_key()
    if not api_key:
        st.warning(
            "⚠️ API Key Gemini belum diisi. Silakan masukkan API key pada "
            "sidebar terlebih dahulu untuk mulai bertanya."
        )
        st.stop()

    # Tampilkan & simpan pertanyaan user
    st.session_state.messages.append({"role": "user", "content": prompt})
    with st.chat_message("user", avatar="🧑‍🎓"):
        st.markdown(prompt)

    # Minta jawaban dari Gemini
    with st.chat_message("assistant", avatar="🎓"):
        with st.spinner("Mencari jawaban di buku panduan KP..."):
            try:
                client = get_client(api_key)
                jawaban = minta_jawaban(client, st.session_state.messages)
            except Exception as e:  # noqa: BLE001
                jawaban = (
                    "Maaf, terjadi kesalahan saat menghubungi layanan Gemini. "
                    "Periksa kembali API key atau koneksi internet Anda.\n\n"
                    f"Detail: `{e}`"
                )
        st.markdown(jawaban)

    st.session_state.messages.append({"role": "assistant", "content": jawaban})
