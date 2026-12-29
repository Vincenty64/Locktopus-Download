[← Home](../README.en.md) · [Polski](Shamir-PL.md)

# How does Adi Shamir’s secret sharing scheme work?

> **You can create between 2 and 255 Shamir shares.** In Settings, you also choose the threshold, the minimum number of distinct shares required alongside your password to open the file. You can require anything from two shares to the entire set. With 10 shares, for example, you could choose 3 of 10, 7 of 10 or 10 of 10.

In this **two-of-three** example, Locktopus creates three share files. Any two can reconstruct the entire additional key. How is that possible? Each share contains a calculated value for **every byte of the key**. Combining two distinct results lets the app separate the key byte from the randomness introduced when creating the shares.

**A graphical example.** Imagine hiding the number **7**. Draw a straight line that crosses the vertical axis at 7. Choose its slope at random. Suppose it rises by 4 for each step to the right. The three shares correspond to points **A (1, 11)**, **B (2, 15)** and **C (3, 19)**.

![The solid line through A, B and C crosses the vertical axis at 7. The dashed line also passes through A but crosses the axis at 9.](Shamir.svg)

- **You have only A.** A line starting at 9 and rising by 2 also passes through (1, 11). The point alone cannot tell you whether the hidden number is 7, 9 or another value.
- **You have A and C.** The line rises by 8 over two steps, or 4 per step. Move one step back from A to the vertical axis and you get **11 − 4 = 7**. You can do this without B. Any other pair determines the same line.

## When does a parabola come into play?

**In this three-of-five example**, each of the five shares corresponds to a point on a parabola. As with the straight line, the secret is the value where the curve crosses the vertical axis at *x = 0*.

![Both parabolas pass through A and E. The solid curve crosses the vertical axis at 20 and the dashed curve at 15. Only the solid curve passes through C.](Shamir-3-of-5.svg)

- **You have A and E.** Both parabolas pass through these points. One gives the secret **20**, the other **15**. These are just two of many possibilities.
- **You add C.** At *x = 3*, point C has a value of **2**. The dashed curve gives **6** there, ruling it out. Only one parabola passes through A, C and E. The secret is **20**. Any other three of the five shares give the same result.

**The threshold determines the maximum degree of the polynomial.** If unlocking requires *k* shares, the degree is at most *k − 1*. Both three-of-five and three-of-ten require three distinct shares from one set. The app draws fresh coefficients for each new set. Keep shares from different sets separate.

| Shares required | Maximum degree |
|---|---:|
| 2 of 3 | 1 (line) |
| 3 of 5 | 2 (parabola) |
| 4 of 7 | 3 |
| 5 of 10 | 4 |
| 100 of 255 | 99 |
| 255 of 255 | 254 |

Both graphs illustrate the principle using real numbers. Locktopus works with bytes in the finite field **GF(256)**.

<details>
<summary>How does Locktopus calculate the 64 bytes of the key?</summary>

Each of the 256 elements of **GF(256)** fits in one byte. Addition corresponds to XOR, and multiplication follows the rules of this field.

For a threshold of two, the app independently draws a random coefficient *a* for each key byte *s*. For share number *x*, it calculates `f(x) = s + a·x`. Each `.share` file includes the share number, set identifier, threshold and 64 calculated values. Given a single share, each of the 256 possible values of *s* fits the result for an equally likely choice of *a*.

When opening the file, the app uses **Lagrange interpolation** to calculate `f(0)` for each byte from the supplied shares. At zero, the term `a·x` disappears, leaving exactly *s*. This reconstructs all 64 bytes of the additional key. You still need the password to open the file.

For a three-of-five setup, the app draws two random coefficients per byte and uses `f(x) = s + a·x + b·x²`. Three distinct shares now determine the value at zero. Five is the total number of shares created.

</details>

**Using a password and shares to open a vault or password database**

Imagine someone copies your DAT file and learns your password. If you choose **Password and Shamir shares** when creating the file, the normal unlock process also requires a minimum number of `.share` files. You choose how many shares to create and how many must be presented together.

**How do you use a two-of-three setup?**

1. **Create the shares.** Select share protection, set the total to 3 and the threshold to 2. The app generates a random additional key independent of your password, splits that key into three shares and saves each in a separate file. Only the additional key is split.
2. **Store them separately.** Keep the first share on your laptop, the second on a USB drive you carry separately and the third on a spare drive in a safe place. Someone who steals only the laptop and gains access to its files has just one share.
3. **Open the file.** Select the DAT file, enter your password and add two distinct `.share` files from the same set. Use the first and second for everyday access. If you lose the USB drive, use the first and third. The app reconstructs the additional key and uses it together with your password to unlock the data.

**Sharing a family archive.** You could also give one share to each of three people. Opening the archive requires any two of their shares and the password. The app checks files, so anyone who keeps copies of two distinct shares and knows the password can open the archive alone later.
