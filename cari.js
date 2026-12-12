// Saring kartu skill menurut nama dan deskripsi. Tanpa JS semua skill tetap tampil (isi halaman statis).
const cari = document.getElementById("cari");
const jumlah = document.getElementById("jumlah");
const kartu = [...document.querySelectorAll(".skill")];
cari.addEventListener("input", () => {
  const kata = cari.value.toLowerCase().split(/\s+/).filter(Boolean);
  let n = 0;
  for (const k of kartu) {
    const teks = k.textContent.toLowerCase();
    const cocok = kata.every((w) => teks.includes(w));
    k.hidden = !cocok;
    n += cocok;
  }
  jumlah.textContent = `${n} skill`;
});
