# Sharp quantitative Brunn–Minkowski in high dimension

Proof draft. Conditional on the cited preprint; independent review is outstanding.

The [convex hull argument](hull.md) already gives the conjectured dimension dependence in every dimension. Here we obtain the **sharp numerical coefficient for every even dimension at least 8**, and the same bound in all dimensions $d\ge8$. The additional input is [Liu, Sun and Xiong, Theorem 1.2](https://arxiv.org/pdf/2610.10152v2#page=2), the centered logarithmic Minkowski inequality. We use this recent preprint as stated. The proof varies both bodies.

Let $K,L$ be convex bodies of volume one, translated to put both centroids at zero, and let
$$
 M_t=(1-t)K+tL,\quad r(t)=|M_t|^{1/d},\quad l(t)=\log r(t),\quad
 \alpha=\inf_b|K\triangle(L+b)|.
$$
For $d\ge8$ and $0<s<1$ we claim
$$
 \boxed{ \log |(1-s)K+sL| \ \ge\ \frac{s(1-s)}{2d}\alpha^2. }       \tag{1}
$$
In particular $r(s)-1\ge s(1-s)\alpha^2/(2d^2)$ and $P_L(K)-d\ge\alpha^2/(2d)$ by the derivative at zero. To see sharpness in even dimensions, compare a cube with a box whose side lengths are multiplied by $e^v$ in half the directions and $e^{-v}$ in the others. Then $\alpha=2(1-e^{-dv/2})$ for $v\ge0$ and the log volume on the left of (1) is $(d/2)\log(1+2s(1-s)(\cosh v-1))$. The ratio of the two sides tends to one as $v\downarrow0$.

## 1. Local estimates from the centered inequality

In the conventions of [the hull note](hull.md), (1) gives denominators $8d^2$ for the sum and $2d^2$ for the perimeter. Indeed with $p,q$ the volume roots of the original bodies and $s=q/(p+q)$ one has $4s(1-s)\ge\min(p,q)/\max(p,q)$. For even $d$ the boxes with $s=1/2$ prove the first denominator sharp and their perimeter limit does the same for the second.

The function $l$ is concave, is zero at both endpoints and has maximum $H\ge0$. We may assume $l(s)<2s(1-s)/d^2$, since otherwise $\alpha\le2$ suffices. Concavity gives
$$
 H\le l(s)/\min(s,1-s)\le2/d^2 .
$$
For $0\le t<s$ take $i=1$, and for $s<t\le1$ take $i=0$. In each part measure the change **relative to the far endpoint in the direction of travel towards the cut at $s$**. In formulas put
$$
 y=-(i-t)l'(t),\quad F=1-\tfrac{19}{10} y,\quad
 g_t=\operatorname{centroid}(M_t),\quad h=h_{M_t-g_t},\quad X=h_{M_i}/h .
$$
In particular $y\le l(t)$ by concavity. Although $M_t$ need not be centered, the body with support $h$ is centered, as is $M_i$. Use the cone probability measure
$$
 d\nu_t=\frac{h\,dS_{M_t}}{d|M_t|},
$$
where the denominator is dimension times volume. Writing $E$ for integration with respect to $\nu_t$ at fixed $t$, one has
$$
 E X=1-y,\qquad E\log X\ge -l(t).                            \tag{2}
$$
Indeed $\int h_{M_t}\,dS_{M_t}=d|M_t|$, translations integrate to zero, and $h_{M_i}-h_{M_t}=(i-t)(h_L-h_K)$. The volume derivative is $\int(h_L-h_K)\,dS_{M_t}$. The second assertion is the cited logarithmic Minkowski inequality.

We will use
$$
 (E|X-F|)^2\ \le\ 2(1+4.8(-y)_+)(l-y).                        \tag{3}
$$
To prove it set $\Phi(u)=u-1-\log u$. Differentiation gives
$$
 \Phi(u)\ge\frac{3(u-1)^2}{2(1+2u)},\qquad u>0 ,
$$
since the derivative of the difference is $(u-1)^3/[u(1+2u)^2]$. Here $F>0.9$ since $y\le2/d^2\le1/32$. By (2)
$$
 E\Phi(X/F)\le l+\log F+\frac{0.9 y}{F}\le l-y .
$$
For the last inequality the function $\log F+0.9y/F+y$ is zero at zero and has derivative $(F-1)(F-0.9)/F^2$ with respect to $y$. Apply Cauchy–Schwarz to obtain
$$
 (E|X-F|)^2\le 2(1-1.9y)(1-1.3y)(l-y).
$$
For $y\ge0$ both factors are at most one. For $y=-x\le0$ with $x\le0.64$ the product is $1+3.2x+2.47x^2\le1+4.8x$.

For $x\ge0.64$ use $\min(u,F)\ge1+\log u-e^{-F}u$ for $u>0$, by the tangent bound on the logarithm at $1$ and at $e^F$. Therefore
$$
 E|X-F|\le 2.9x+2l+2(1+x)e^{-1-1.9x}\le 2.9x+0.425.
$$
Indeed $l\le1/32$, the last exponential term decreases in $x$, and $e^{2.216}>9.1$ by the Taylor sum through degree seven. Finally $2x(1+4.8x)-(2.9x+0.425)^2=1.19x^2-0.465x-0.180625$ is positive and increasing from $0.64$ onwards. This proves (3). All terminating decimals here denote exact rationals.

## 2. A single moving family with two reference endpoints

First use smooth bodies of positive curvature. Put $a(t)=r(t)^{-1.9}$ and set
$$
 B_t=a(t)M_t+b_t,\qquad b_0=0,\qquad b'_t=\frac{a(t) F}{i-t}g_t.
$$
The piecewise formula defines a continuous path by integration. For fixed $s$ the denominator stays away from zero on each piece. Only the translation at the final endpoint is free. The reason for this choice is the normal velocity at outer normal $u$,
$$
 \partial_t h_{B_t}(u)=\frac{a(t)}{i-t}\,[h_{M_i}(u)-F h(u)].
$$
In fact, differentiating $a h_{M_t}$ gives $a(h_{M_i}-Fh_{M_t})/(i-t)$. The translation cancels the centroid term exactly.

The symmetric difference of the endpoint bodies is bounded by the integrated absolute normal velocity against area measure. For example, differentiate the integral of each smooth compactly supported test function of absolute value at most one over the moving body. The transport formula gives its boundary integral against the normal velocity. Integrate in time on the two pieces and take the supremum of these tests, obtaining the $L^1$ distance of the indicators. The smooth positive-curvature parametrization by the normal makes this ordinary differentiation of smooth domains. Since $dS_{B_t}=a^{d-1}dS_{M_t}$ and $a^d|M_t|=e^{-0.9dl}$, we get
$$
 \alpha\le d\int_0^1 e^{-0.9dl}\frac{E|X-F|}{|i-t|}\,dt .
$$
Use (3) and Cauchy–Schwarz **once across both pieces** to conclude
$$
 \alpha^2\le 2d^2
 \left(\int_0^1 e^{-1.8dl}(1+4.8(-y)_+)\,dt\right)
 \left(\int_0^1\frac{l-y}{(i-t)^2}\,dt\right).                 \tag{4}
$$
In the second integral the integrand is $(l/(1-t))'$ on the left and $-(l/t)'$ on the right. Thus that integral is exactly $l(s)/(s(1-s))$.

For the first integral set $w(t)=1-e^{-1.8dl(t)}$ and let $p$ maximize $l$. The function $w$ is concave and nonnegative with zero endpoints. It increases up to $p$ and decreases thereafter. Keeping the factors $1-t$ and $t$ in $(-y)_+$ and extending each positive part across its entire monotonicity interval gives
$$
 1.8d\int_0^1 e^{-1.8dl}(-y)_+\,dt
 \le \int_0^p(1-t)w'(t)\,dt-\int_p^1 tw'(t)\,dt
 =w(p)+\int_0^1w(t)\,dt \le 3\int_0^1w(t)\,dt .
$$
The last step compares $w$ with the tent having the same peak. Thus the first factor in parentheses in (4) is at most
$$
 1-\left(1-\frac{3\cdot4.8}{1.8d}\right)\int_0^1w(t)\,dt\le1
$$
for $d\ge8$. Substitution in (4) proves (1).

Finally, approximate each input in Hausdorff distance by smooth positive-curvature bodies, translate to centroid zero and normalize the volumes. Such approximations can be made by smoothing the support function by rotations and adding a vanishing Euclidean ball. Volumes, centroids and Minkowski sums converge. Indicators converge in $L^1$ since boundaries have measure zero, and the change in $\alpha$ is bounded by the sum of the two $L^1$ changes uniformly over translations. Thus (1) passes to all convex bodies.

The centering in (2) and the permitted translation in (1) play different roles. The result concerns the best translate. This argument alone gives no assertion with $|K\triangle L|$ at fixed centroids in place of $\alpha$.
