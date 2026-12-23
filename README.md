# Convex geometry notes

**Proof drafts.** These notes concern two different ways convex bodies can be close. None of the three arguments has been independently verified in full.

- [Minkowski sums and overlap](hull.md). Two convex bodies have volume one. If the set of their midpoints has volume close to one, how much do they overlap after translation? The estimate is a deduction from Theorem 1.1 of [Liu, Sun and Xiong](https://arxiv.org/abs/2610.10152v2). It requires both sets to be convex.
- [A sharper estimate for dimensions eight and above](sharp-sums.md). The coefficient in this draft is attained in the limit by boxes in even dimensions. The argument uses Theorem 1.2 of the same preprint. The two cited theorems are taken as inputs; their proofs are not checked here.
- [Stability of the volume product](ellipsoids.md). If a convex body with centroid zero and its polar nearly maximise the volume product, the draft gives an ellipsoid of the same volume with little volume in the symmetric difference. The constant does not grow with dimension. This is a volume estimate, not a bound on the distance between the boundaries. The [entropy estimate](entropy.md) and [observation and coupling argument](observation.md) are included. They rely on [Bizeul, Corollary A.3](https://arxiv.org/pdf/2607.29458#page=14). The stochastic limiting arguments need independent review.

## Arithmetic check

Run `python -I check_sharp.py` with Python 3 and assertions enabled. It checks the rational scalar inequalities used in the high-dimensional Minkowski-sum argument. It does not check the geometric deductions, the stochastic proof, or the cited preprints. No publication-priority claim is made.

## Matrix Mahler for cube projections (proof draft)

[The matrix note](matrix-projections/mahler-lift.md) concerns hyperplane projections of a cube (at most one extra generator) and their polars. It is not a proof of the general matrix conjecture. The recorded exact polynomial check certified both inequalities in 34.4 seconds; it does not verify the analytic reduction. Boundary cases with zero kernel coordinates use the cited external scalar Mahler theorem and equality classification, which have not been independently reviewed here. Reproduce the polynomial check with python matrix-projections/mahler-lift-all.py.
