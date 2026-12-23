# A short route from Gaussian noise to stability of the volume product

Proof draft. The main external input is [Bizeul's quadratic variance estimate, Corollary A.3](https://arxiv.org/pdf/2607.29458#page=14). The cited estimate is taken as given. The stochastic steps have not been independently verified.

## Statement in ordinary language

Among centered solids in a fixed dimension, ellipsoids maximize the product of a solid's volume and its polar's volume. If the product is almost as large as possible, we can fit an ellipsoid of exactly the same volume with little material left over on either side. The estimate below works with one numerical constant in all dimensions. It controls the **fraction of volume** that differs, with no assertion of small pointwise boundary error.

## Claims

Let $K$ be a convex body containing zero in its interior, and let either $K$ or $P=K^\circ$ have centroid zero. Set $B=B_2^n$, $\omega=|B|$,
$$
 r=|K|\,|P|/\omega^2,\qquad \eta=1-r .
$$
For an origin-centered ellipsoid $E$ with $|E|=|K|$ chosen as below,
$$
 \boxed{\quad
 \left(\frac{|K\triangle E|}{|K|}\right)^2+
 \left(\frac{|P\triangle E^\circ|}{|E^\circ|}\right)^2
 \le 384\,\eta .\quad} \tag{1}
$$
If $K$ has centroid zero, the covariance ellipsoid rescaled to volume $|K|$ itself satisfies the one-body estimate
$$
 \frac{|K\triangle E|^2}{|K|^2}\le 24\,\eta . \tag{2}
$$
For the isotropic constants of the same polar pair, the method also gives
$$
 0\le n\log\frac{L_K L_P}{L_B^2}\le 9\log(1/r). \tag{3}
$$
This compares against the **ball** and contains a volume factor. It does not settle the maximum of the isotropic product.

## 1. The probability inequality being used

For centered log-concave laws $X,Y$ of finite positive definite covariances, let $G_X,G_Y$ be their matching Gaussians and $h$ denote differential entropy. The [marginal estimate](entropy.md), equation (4), gives
$$
 H(X\mid G_X)+H(Y\mid G_Y)
 \le 9\left(n\log(2\pi)-h(X)-h(Y)+\sup_{\pi}\mathbb E_\pi X\cdot Y\right). \tag{4}
$$
The supremum is over couplings. To verify the Gaussian benchmark directly, for covariances $UU^T,VV^T$ write $s_j$ for singular values of $U^TV$. The Gaussian coupling supremum is $\sum s_j$ by an orthogonal coupling of the whitened laws, and $\det(U^TV)$ has absolute value $\prod s_j$. Use $\log s\le s-1$, with equality at the standard Gaussian pair. The entropy estimate applies after separate whitening with the correspondingly transformed cost, even if the two Gaussians are different.

The proof of (4) only needs the observation equations and entropy identity in the [first section of the observation note](observation.md), the mean coupling by freezing correlations at partition endpoints, then [entropy.md](entropy.md) through (4). It avoids the gain lemma and the logarithmic comparison. For this pairing cost the mean coupling can be chosen directly by singular value decomposition. The remaining centered residuals are drawn independently.

## 2. Passing to radii

First suppose $K$ has centroid zero. Take probability densities $p_K(x)=e^{-\|x\|_K^2/2}/Z_K$ and similarly $p_P$. The gauges need not be symmetric. They are nonnegative convex, so both densities are log-concave. By radial integration
$$
 Z_K=(2\pi)^{n/2}|K|/\omega,\qquad h(p_K)=\log Z_K+n/2.
$$
Equivalently the law is $RU$ where $U$ is uniform on $K$ and $R$ an independent chi variable with $n+2$ degrees of freedom. Thus $X$ of law $p_K$ is centered. Center $Y$ of law $p_P$ by subtracting its mean, leaving both entropy and the pairing expectation unchanged. Since
$$
 x\cdot y\le \|x\|_K\|y\|_P\le(\|x\|_K^2+\|y\|_P^2)/2,
$$
the original pairing is at most $n$ in expectation. Hence (4) bounds the sum of the two relative entropies to moment Gaussians by $9\log(1/r)$, in particular $r\le1$.

The covariance of $RU$ is $(n+2)\operatorname{Cov}U+\operatorname{Var}(R)(\mathbb EU)(\mathbb EU)^T$. Since the relative entropy to the moment Gaussian is its entropy minus that of $RU$, this gives a lower bound $n\log(L_K/L_B)$ on the first term and the analogous bound for $P$. The ball minimizes the individual isotropic constant by filling the shortest radii first in covariance coordinates. This proves (3).

## 3. Recovering a single polar pair

Project $X$ and its matching Gaussian to their directions on the sphere. The first direction law is that of a uniform point in $K$, and the second that of a uniform point in the covariance ellipsoid $E$ scaled to volume $|K|$. Their angular densities relative to uniform probability are $\omega\rho^n/|K|$ for the respective radial functions $\rho$. Their $L^1$ distance thus equals $d=|K\triangle E|/|K|$. By data processing and Pinsker,
$$
 d^2\le 18 \log(1/r).
$$
For $\eta\le1/6$, use $\log(1/r)\le\eta/(1-\eta)$, and for larger $\eta$ use $d\le2$. This gives (2).

To compare the **same ellipsoid's polar** with $P$, put $A=K\cap(-K)\cap E$. It is symmetric and $|A|\ge(1-d)|K|$ by the union bound. Moreover $P\cup E^\circ\subset A^\circ$. By the ordinary symmetric Blaschke–Santaló inequality (also proved in §2), when $d<1$,
$$
 |P\setminus E^\circ|\le \frac{d}{1-d}|E^\circ|,
 \qquad
 |P\triangle E^\circ|/|E^\circ|\le\eta+\frac{2d}{1-d}.
$$
For $\eta\le1/80$, we have $d\le4.3\sqrt\eta<0.49$. Thus the last bound is at most $17\sqrt\eta$.

If only $P$ has centroid zero, apply the preceding construction with $P$ first to obtain an ellipsoid $F$ of volume $|P|$. Choose $E$ by shrinking $F^\circ$ to volume $|K|=r|F^\circ|$. The change costs $\eta|F^\circ|$ on that side and $\eta |E^\circ|$ on the other. The two ratios in (1) are at most $(17\sqrt\eta+\eta)/r$ and $4.3\sqrt\eta+\eta$ respectively, bounded by $18\sqrt\eta$ and $5\sqrt\eta$ in the small range. Since $18^2+5^2<384$, this suffices.

For $\eta\ge1/80$ the ratio on the centered side is at most $(\sqrt{24}+1)\sqrt\eta$ by (2), allowing the extra volume adjustment when only $P$ is centered. The other ratio is at most two. The sum of squares is therefore bounded by $(36+320)\eta$. This proves (1).

## 4. Why the exponent is optimal

Already in the plane take $\rho_t(\theta)=1+t\cos(4\theta)$ for small $t>0$. The curvature numerator $\rho^2+2(\rho')^2-\rho\rho''$ remains positive. The support function equals $\rho_t(\theta)+O(t^2)$ uniformly, since moving the angle by $s$ gains at most $4t|s|$ in radius and costs at least a constant times $s^2$ in the cosine on the relevant half-circle. Radial integration for the body and its polar gives $\eta=O(t^2)$ by cancellation of the first harmonics in the integrals.

For every origin-centered ellipse, the inverse squared radial function is a trigonometric polynomial with frequencies zero and two. The inverse squared radial function of our body has fourth cosine coefficient $-2t+O(t^2)$. Any approximating ellipse with inradius below $1/2$ misses a fixed cap of the body for small $t$. Otherwise its squared radial function is at least $1/4$, so taking reciprocals changes the $L^1$ difference of squared radii by at most a fixed factor. The fourth coefficient forces this difference to be at least $c t$. The area of the symmetric difference is half that integral. Thus no power strictly smaller than two on the left of (1) or (2) can work uniformly.
