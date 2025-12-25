
# 🚀 Sıfırdan Orta Seviye JavaScript Developer Olma Rehberi

Bu doküman, **hiç JavaScript bilmeyen birinin** adım adım **orta seviye JavaScript developer** olabilmesi için hazırlanmıştır.
Senior JavaScript developer bakış açısıyla sade, mantıklı ve projeye dayalıdır.

---

## 🎯 HEDEF
- JavaScript mantığını tam kavramak
- DOM ile gerçek web etkileşimleri yapmak
- API kullanabilmek
- React ve modern frontend dünyasına hazır olmak

---

## 0️⃣ BAŞLAMADAN ÖNCE

### Gerekli Araçlar
- Bilgisayar
- Google Chrome
- VS Code

### Öğrenme Ortamı
- Chrome DevTools (F12 → Console)
- CodePen / JSFiddle

---

## 1️⃣ JAVASCRIPT TEMELLERİ

```js
console.log("Merhaba JavaScript");
```

- Yorum satırları
- Console kullanımı
- Hata okuma

---

## 2️⃣ DEĞİŞKENLER VE VERİ TİPLERİ

```js
let name = "Ahmet";
const age = 25;
```

### Veri Tipleri
- string
- number
- boolean
- null
- undefined

---

## 3️⃣ KOŞULLAR

```js
if (age >= 18) {
  console.log("Giriş serbest");
} else {
  console.log("Giriş yasak");
}
```

- if / else
- === kullanımı

---

## 4️⃣ DÖNGÜLER

```js
for (let i = 0; i < 5; i++) {
  console.log(i);
}
```

- for
- while

---

## 5️⃣ FONKSİYONLAR

```js
function greet(name) {
  return `Merhaba ${name}`;
}
```

### Arrow Function
```js
const greet = (name) => `Merhaba ${name}`;
```

---

## 6️⃣ ARRAY VE OBJECT

### Array
```js
let fruits = ["elma", "armut", "muz"];
```

### Object
```js
let user = {
  name: "Ahmet",
  age: 25,
  isAdmin: true
};
```

---

## 7️⃣ DOM MANIPULATION

```html
<button id="btn">Tıkla</button>
```

```js
document.getElementById("btn").addEventListener("click", () => {
  alert("Tıklandı");
});
```

- querySelector
- addEventListener
- innerHTML
- classList

---

## 8️⃣ ASYNC & FETCH

```js
async function getData() {
  const res = await fetch("https://jsonplaceholder.typicode.com/posts");
  const data = await res.json();
  console.log(data);
}
```

---

## 9️⃣ HATA YÖNETİMİ

```js
try {
  riskyCode();
} catch (err) {
  console.log(err.message);
}
```

---

## 🔟 MİNİ PROJELER

- To-Do List
- Counter App
- API Listeleme
- Form Validation
- Modal / Popup

---

## 🧠 ORTA SEVİYEYE GEÇİŞ

- ES6+
- Map / Filter / Reduce
- LocalStorage
- Modular JS

---

## ⏱️ ÖNERİLEN SÜRE

| Süre | Seviye |
|-----|--------|
| 1 Hafta | Temel |
| 1 Ay | Junior |
| 2 Ay | Orta Seviye |

---

## 🚀 SONRA NE?

- React
- TypeScript
- Node.js
- Gerçek projeler

---

📌 **Bu dosyayı düzenli kullan, kod yazarak ilerle.**
