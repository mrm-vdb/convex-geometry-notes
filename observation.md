# Normalized observation and coupling of the means

Proof draft. Write $h_i=H(\mu_i\mid\gamma_i)$ for the entropy relative to the standard Gaussian after whitening. Write $J(B)=B-I-\log B$. Gaussian cost notation is defined in [the entropy note](entropy.md).

## Normalized observation

First take compactly supported isotropic log-concave inputs. In each block start with the input law and form a random posterior of density
$$
 p_s(x)=p_0(x)\exp(\theta_s\cdot x-x^T P_s x/2-\psi_s),
$$
with normalizing log partition $\psi_s$, mean $u_s$, covariance $A_s$, and
$$
 dP_s=A_s^{-1}\,ds,\qquad
 d\theta_s=A_s^{-1/2}\,dW_s+A_s^{-1}u_s\,ds,
 \qquad P_0=0,\quad \theta_0=0.
$$
Each $W_i$ is Brownian relative to the joint past. The correlations across blocks will be chosen below. Itô differentiation of the normalized exponential gives
$$
 dp_s(x)=p_s(x)(x-u_s)^T A_s^{-1/2}dW_s,\qquad
 du_s=A_s^{1/2}dW_s,\quad
 dA_s=-A_s ds+A_s^{1/2}\left(\sum_j M_j dW_{s,j}\right)A_s^{1/2}.
$$
Here $M_j=\mathbb E_{p_s}[YY^T Y_j]$, $Y=A_s^{-1/2}(x-u_s)$. The standardized posterior remains isotropic log-concave. We use $\sum_j M_j^2\le C I$. For example, a uniform Poincaré inequality gives this by duality, since the Hilbert–Schmidt norm of $\mathbb E YY^T(v\cdot Y)$ is bounded by the maximum standard deviation of $Y^T L Y$ over symmetric $\|L\|_{\rm HS}=1$, bounded using $\mathbb E|2LY|^2=4$.

Put $B_s=e^s A_s$ and $H_s=B_s^{-1}$. In particular
$$
 d\log\det B_s=\sum_j\operatorname{tr}(M_j)dW_{s,j}
               -\tfrac12\operatorname{tr}\sum_j M_j^2 ds.                  \tag{1}
$$
All equations initially hold up to bounded stopping regions. The coefficients in $(P,\theta)$ are locally Lipschitz where $A>0$ by compact support. On finite time intervals $B$ has a deterministic upper bound depending on the support. Formula (1) has bounded drift and bounded quadratic variation rate in each fixed dimension by the third-moment estimate. Hence $\log\det B$ cannot diverge to minus infinity at finite time. This bounds $A^{-1}$ pathwise on such intervals and prevents explosion of $P,\theta$ by their displayed equations. Thus $B$ is a bounded martingale on each finite interval and $\mathbb E B_s=I$. Likewise integrating $p_s$ against any bounded test gives a bounded martingale. In particular a draw from the posterior at a fixed time recovers the original marginal after averaging.

For any time $s$ the exact differential entropy formula is
$$
 \mathbb E h(p_s)=h(p_0)-d_i s/2 .
$$
Indeed apply Itô to $p_s\log(p_s/p_0)$ and integrate over the support. The drift is $\frac12\int p_s|A_s^{-1/2}(x-u_s)|^2 dx=d_i/2$. For equality after removing stops, the stochastic coefficient is the standardized covariance of the log likelihood ratio with $x$. Alternatively the following uniform integrability argument avoids bounding this coefficient. At stopped times the entropy drop formula holds by localization with bounded parameters. The relative entropy $\int p_s\log(p_s/p_0)$ equals $\int p_s\log p_s-\int p_s\log p_0$. The second term is uniformly integrable over bounded stops by truncating the integrable $\log p_0$ under $p_0$ and using the bounded test martingales. For the first term, the entropy of an isotropic log-concave density is between two finite constants in each fixed dimension. Hence $\int p_s\log p_s$ differs from $-\frac12\log\det A_s$ by a bounded amount. Formula (1) gives a bounded second moment of the log determinant over bounded stops. This justifies the equality.

The maximum-entropy property of a Gaussian of given covariance now gives
$$
 0\le\mathbb E H(p_s\mid N(u_s,A_s))
    =h_i+\tfrac12\mathbb E\log\det B_s .
$$
Consequently
$$
 \mathbb E\operatorname{tr}J(B_s)=-\mathbb E\log\det B_s\le2h_i,
 \qquad
 \mathbb E\int_0^s\operatorname{tr}\sum_j M_j^2\,dr\le4h_i.              \tag{2}
$$

## Coupling and the terminal residual

Choose instantaneous Brownian correlations so that the mean processes satisfy
$$
 \mathbb E u_t^T Q u_t
 \ge \int_0^t e^{-s}\mathbb E b(B_s)\,ds-\eta.
$$
For example maximize the Gaussian covariance cost at left partition endpoints over block correlations with identity diagonal blocks, up to arbitrary small error using a countable dense list. Freeze the correlation until the next endpoint, using that matrix's square root on fresh Brownian increments. Each block retains its prescribed diffusion law and the joint value follows by Itô isometry. The error goes to zero by uniform continuity of the objective on bounded covariances and compact correlation sets, and continuity of each marginal path. Their laws are fixed regardless of the mesh, so the modulus of continuity tends to zero in expectation.
