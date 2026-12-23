# An entropy proof using only the early observation and Gaussian noise

Proof draft. The non-elementary geometric input is [Bizeul, Corollary A.3](https://arxiv.org/pdf/2607.29458#page=14), also used in [Bizeul, Klartag and Lehec, Lemma 6.1](https://arxiv.org/pdf/2610.05474v2#page=21). We take that preprint's estimate as given. Standard stochastic calculus and Gaussian integration by parts are used throughout.

## A third-moment estimate relative to entropy

For any centered isotropic log-concave vector $X$ put $h_X=H(X\mid\gamma)$ and $T_{ijk}=\mathbb E X_iX_jX_k$. Then
$$
 \boxed{\quad \|T\|_{\rm HS}^2\le32h_X.\quad} \tag{1}
$$
In particular this can be much smaller than the dimension bound $8d$.

Indeed set $Y_t=e^{-t}X+\sqrt{1-e^{-2t}}G$ for independent standard Gaussian $G$. Its law is still isotropic and log-concave, with third tensor $T_t=e^{-3t}T$. For $t>0$ write $s=\nabla\log(f_t/\gamma)$ for the relative score. Use the vector test $F_i(y)=\sum_{jk}(T_t)_{ijk}(y_jy_k-\delta_{jk})$. Integration by parts gives
$$
 \mathbb E\langle s(Y_t),F(Y_t)\rangle
 =\mathbb E[\langle Y_t,F(Y_t)\rangle-\operatorname{div}F(Y_t)]
 =\|T_t\|_{\rm HS}^2.
$$
The divergence and linear terms vanish by centering. Each $F_i$ has mean zero. For every real symmetric matrix $M$, expanding the independent Gaussian component gives
$$
 \operatorname{Var}(Y_t^T M Y_t)
 =e^{-4t}\operatorname{Var}(X^T M X)+2(1-e^{-4t})\|M\|_{\rm HS}^2
 \le (2+6e^{-4t})\|M\|_{\rm HS}^2.
$$
Here the three centered terms, two quadratic and one mixed, are uncorrelated by independence and centering. The inequality is Bizeul's Corollary A.3 applied to $X$. Sum over the slices of $T_t$ and use Cauchy–Schwarz. The relative Fisher information is at least $e^{-6t}\|T\|_{\rm HS}^2/(2+6e^{-4t})$. The integral of the coefficient from zero to infinity, by $u=e^{-2t}$, is
$$
 \frac14\int_0^1\frac{u^2}{1+3u^2}\,du
 =\frac{1-\pi/(3\sqrt3)}{12}>\frac1{32}.
$$
The Ornstein–Uhlenbeck equation $\partial_t f_t=\operatorname{div}(f_t s)$ gives $\partial_t h_{Y_t}=-\mathbb E|s|^2$. It suffices to integrate on compact subintervals of positive times and use nonnegativity and $h_{Y_t}\le h_X$ by data processing. These computations apply directly to bounded inputs after positive smoothing. For general inputs truncate to balls, recenter and whiten, passing by moment and entropy convergence.

## How long does the entropy survive?

Run the normalized observation of [observation.md](observation.md). Let $h_i(s)$ be the expectation of the entropy of the posterior relative to its own moment Gaussian. Its initial value is $h_i$. By (1)–(2) there,
$$
 h_i(s)=h_i-\frac14\int_0^s
 \mathbb E\|\mathcal T_i(u)\|_{\rm HS}^2 du,
$$
where $\mathcal T_i$ is the third moment tensor of the **whitened** posterior. At every time and for every realization the posterior is log-concave. Apply (1) to that law after whitening. Hence
$$
 h_i'(s)\ge-8 h_i(s),\qquad h_i(s)\ge e^{-8s}h_i. \tag{2}
$$

## From finite observation horizons to the full deficit

After whitening the centred marginal laws, let $Q$ be the transformed symmetric quadratic cost, $b_\mu$ its maximum expected value over couplings of those laws, and $b(B)$ the corresponding Gaussian optimum at covariances $B_i$. Put $D_g=\sup_B(\sum_i c_i h(N(0,B_i))-b(B))$, $d(B)=D_g-\sum_i c_i h(N(0,B_i))+b(B)$, $\Delta=D_g-\sum_i c_i h(\mu_i)+b_\mu$, and $E=\sum_i c_i H(\mu_i\mid\gamma_i)$; $h$ denotes differential entropy and $\gamma_i$ the standard Gaussian. Work with positive weights and finite $D_g$. First take bounded isotropic inputs. For any finite $T$, use the mean coupling construction of [observation.md](observation.md) up to $T$, then draw centered posterior residuals independently given the history. The resulting marginals are the required input laws. Residual cross terms vanish and the expected residual contribution from diagonal blocks is $e^{-T}\operatorname{tr}Q$ since $\mathbb E B_i(T)=I$. Therefore, choosing a sufficiently fine mesh for each $\epsilon>0$,
$$
 \Delta+\epsilon\ \ge\
 \int_0^T e^{-s}\Big(\mathbb E d(B_s)+\sum_i c_i h_i(s)\Big)\,ds
 + e^{-T}\big(D_g-\sum_i c_i h(\mu_i)+\operatorname{tr}Q\big). \tag{3}
$$
The integrand before multiplication by $e^{-s}$ is exactly $D_g-\sum c_i h(\mu_i)+\mathbb E b(B_s)$ by cancellation of the log determinants. The notation $\mathbb E d(B_s)$ depends on the chosen mesh. The inequality is understood up to an arbitrarily small additive error with the corresponding mesh. All estimates used below hold uniformly for these couplings, so no limiting joint diffusion is required.

Since $d(B)\ge0$ by definition of the Gaussian supremum, (2) and $T\to\infty$, $\epsilon\to0$ give the explicit universal bound
$$
 \boxed{\quad E=\sum_i c_i H(\mu_i\mid\gamma_i)\le9\,\Delta.\quad} \tag{4}
$$

To remove bounded support, truncate each law to growing balls, recenter and whiten the converging covariances. Log concavity is preserved. Second moments converge by integrability, and entropy by truncation of the integrable log density and the determinant correction. Coupling costs converge by gluing with marginal quadratic transports and applying Cauchy–Schwarz. This passes (4) to the original laws.
