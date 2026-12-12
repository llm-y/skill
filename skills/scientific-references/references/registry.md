# Registry: cara mencari dan membaca respons

## OpenAlex

- Pencarian: `GET https://api.openalex.org/works?search=<kata>&filter=has_doi:true&per-page=15`
- Filter berguna: `publication_year:2020-2026`, `type:article`, `primary_location.source.id:S...` (jurnal tertentu).
- Field: `results[].doi` (URL `https://doi.org/...`), `display_name` (judul), `publication_year`, `authorships[0].author.display_name`,
  `primary_location.source.display_name` (jurnal), `abstract_inverted_index` (abstrak sebagai indeks kata -> posisi), `id` (`W...`).
- Kuota: tanpa kunci, anggaran harian per IP bisa habis dalam setengah jam pemakaian agent (HTTP 429, "resets at midnight UTC").
  Kunci gratis dari openalex.org, kirim sebagai header `Authorization: Bearer <kunci>`.
- Rekaman tanpa DOI masih bisa dirujuk dengan URL `https://openalex.org/W...`.

## Crossref

- Satu DOI: `GET https://api.crossref.org/works/<doi>` -> `message.title[0]`, `message.author[0].family`, `message.issued.date-parts[0][0]`,
  `message.container-title[0]`. 404 = tidak terdaftar di Crossref (cek DataCite sebelum menyimpulkan karangan).
- Pencarian: `GET https://api.crossref.org/works?query.bibliographic=<judul atau kutipan>&rows=10`.
- Kirim User-Agent yang jelas. Jangan mengirim alamat email pengguna tanpa izin.

## DataCite

- Satu DOI: `GET https://api.datacite.org/dois/<doi>` -> `data.attributes.titles[0].title`, `creators[0].familyName`, `publicationYear`.
- Berisi DOI arXiv (`10.48550/arXiv.<id>`), Zenodo, dataset, perangkat lunak.

## BibTeX resmi

- `GET https://doi.org/<doi>` dengan header `Accept: application/x-bibtex; charset=utf-8` (Crossref dan DataCite). Kunci entri dari
  registry (mis. `Tohka_2021`) boleh diganti agar cocok dengan `\cite`, isi field jangan.

## Scopus (butuh kunci institusi)

- `GET https://api.elsevier.com/content/search/scopus?query=DOI(<doi>)` dengan header `X-ELS-APIKey: <kunci>`. `totalResults` 0 berarti
  tidak terindeks Scopus (atau belum). Status jurnal: Serial Title API `https://api.elsevier.com/content/serial/title/issn/<issn>`.
