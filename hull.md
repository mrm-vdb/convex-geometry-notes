# A convex hull inequality and the dimensional conjecture for convex bodies

Proof draft. Conditional on the cited preprint; no independent verification of its proof or claim of priority.

This is a short deduction from the **centered logarithmic Brunn–Minkowski inequality** announced by [Yude Liu, Qiang Sun and Ge Xiong, Theorem 1.1, arXiv:2610.10152v2](https://arxiv.org/pdf/2610.10152v2#page=1). We use their statement as an input. We have not verified their proof. The two estimates below imply the dimensional order in [Harutyunyan, Conjecture 1.4](https://arxiv.org/pdf/1604.04302#page=5) for convex bodies. The problem for an arbitrary measurable set compared with a convex Wulff shape is broader. This note requires convexity of both inputs.

## Midpoint and hull

Let $K,L$ be convex bodies in $\mathbb R^d$, $d\ge2$, translated to have centroids at zero and scaled separately to volume one. Define
$$
 C=\operatorname{conv}(K\cup L),\qquad c=|C|^{1/d},\qquad
 D=|K\triangle L|.
$$
Then
$$
 \boxed{\quad |(K+L)/2|^{1/d}\ \ge\ \frac{c+c^{-1}}2
 \ \ge\ \cosh\!\left(\frac{\log(1+D/2)}d\right).\quad}          \tag{1}
$$

**Proof.** Write $h_K(u)=\max_{x\in K}\langle x,u\rangle$. Let $W$ be the intersection of the half-spaces $\langle x,u\rangle\le\sqrt{h_K(u)h_L(u)}$ over unit $u$. By the cited centered logarithmic Brunn–Minkowski theorem, $|W|\ge1$. We only use $h_W\le\sqrt{h_K h_L}$, so no support-function assumption on the geometric mean is needed.

For $0\le a\le1$,
$$
 \frac{1-a^2}2\,C + aW\ \subseteq\ \frac{K+L}2 .              \tag{2}
$$
Indeed $h_C=\max(h_K,h_L)$, and for $x\ge y\ge0$,
$$
 x+y-(1-a^2)x-2a\sqrt{xy}=(a\sqrt x-\sqrt y)^2\ge0 .
$$
Compare support functions and apply ordinary Brunn–Minkowski to (2). The resulting lower bound is $(1-a^2)c/2+a$. Taking $a=1/c$ proves the first inequality in (1). For the second, $c^d\ge |K\cup L|=1+D/2$ and $\cosh$ increases on the positive half-line. $\square$

The logarithm in (1) is natural. The method is particularly simple because the convex hull, as opposed to the union, has an explicit support function and contains the union. Neither of the two intermediate bodies needs its centroid at zero for the ordinary Brunn–Minkowski step.

## Harutyunyan's normalization

Let $A=\inf_z |K\triangle(z+L)|\le D$. For $0\le D\le2$, $\log(1+D/2)\ge(\log 2)D/2$. Thus
$$
 |(K+L)/2|^{1/d}-1\ge \frac{(\log 2)^2}{8d^2}D^2.            \tag{3}
$$
The function $F(t)=|(1-t)K+tL|^{1/d}$ is concave with endpoint values one. Consequently
$$
 F(t)-1\ge 2\min(t,1-t)(F(1/2)-1).                            \tag{4}
$$
The right derivative at zero is $P_L(K)/d-1$, where $P_L(K)$ is the right derivative of $|K+tL|$ at zero, equivalently the anisotropic perimeter. By (3) and (4),
$$
 \boxed{\ \frac{P_L(K)}d-1\ge\frac{(\log 2)^2}{4d^2}A^2.\ }    \tag{5}
$$
For the original unnormalized inputs $K_0,L_0$ let $r=|K_0|^{1/d}$, $s=|L_0|^{1/d}$ and $\sigma=\max(|K_0|/|L_0|,|L_0|/|K_0|)$. Scaling (5) gives the same right side for $P_{L_0}(K_0)/(d r^{d-1}s)-1$. Taking $t=s/(r+s)$ in (4) and using $2\min(t,1-t)=2/(1+\sigma^{1/d})\ge1/\sigma^{1/d}$ gives
$$
 \boxed{\ \frac{|K_0+L_0|^{1/d}}{r+s}-1
 \ \ge\ \frac{(\log 2)^2}{8 d^2 \sigma^{1/d}} A^2.\ }         \tag{6}
$$
Here $A$ is exactly the relative difference after equalizing volumes and optimizing over translations. These give the dimensional order of (1.16) and (1.17) in the cited preprint under the convention below with constants $4d^2/(\log 2)^2$ and $8d^2/(\log 2)^2$ respectively.

**Volume-ratio convention.** There is an apparent double root in the original statement. Equation (1.12) already takes a $d$th root in the definition of $\sigma$, and (1.17) prints $\sigma^{1/d}$ again. We use the unrooted volume ratio for $\sigma$, as in the scaling in [the proof after (3.2)](https://arxiv.org/pdf/1604.04302#page=10). In other words the factor in (6) is $\min(r,s)/\max(r,s)$. The literal double-root version cannot hold. Fix nonhomothetic unit-volume bodies and replace the second by $\epsilon L$. The deficit on the left is $O(\epsilon)$ while the double-root lower bound would be of order $\epsilon^{1/d}$ with the same positive asymmetry.

## Sharpness

Take the unit cube in even dimension and a box with half the sides scaled by $e^v$ and half by $e^{-v}$. Align the centers, which maximizes the overlap. Then
$$
 D=A=2(1-e^{-dv/2}),\qquad F(1/2)=\cosh(v/2),\qquad
 P_L(K)/d=\cosh v \quad(v\ge0).
$$
At fixed $d$ as $v\downarrow0$, the normalized deficits are respectively asymptotic to $D^2/(8d^2)$ and $D^2/(2d^2)$. This proves the necessity of the order $d^2$ in both denominators. For odd $d$ use the same construction in $d-1$ coordinates with one unchanged. Formula (1) already gives the sharp small-$D$ midpoint coefficient for even $d$.

## Proof checks and scope

* Translation is done separately **before** forming the hull and the logarithmic mean. Separate translations leave the two deficits unchanged. The centered symmetric difference may exceed the optimum over translations, which strengthens the estimates.
* The only deep recent input to (1)–(6) is the stated lower bound on $|W|$. In classes with an independent log-Brunn–Minkowski theorem, the reduction applies using that theorem. 
* For comparison see [Barchiesi on the cube](https://cvgmt.sns.it/document/11435/). That work permits an arbitrary set against a cube. The present convex hull argument does not give a surface-area comparison for a nonconvex input.
