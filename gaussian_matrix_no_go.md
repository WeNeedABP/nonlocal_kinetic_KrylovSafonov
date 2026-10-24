# A general obstruction to fixed-label Gaussian matrix absorption

Version GMN1, written by root on 2026-10-24. Complete deterministic
auxiliary candidate; separate review requested. This excludes a specified
instantaneous positive-matrix argument. It is not a counterexample to the
target estimate, the signed mixed-flux bound, or every Gaussian method.

The rank-one calculation ROG3 suggested this general formulation. It
applies to arbitrary absolutely continuous covariance families, including
families whose auxiliary derivative is indefinite and whose velocity
variance diverges. No power-law form is assumed.

## GMN1 — Exact statement

Work in one position and one velocity dimension. Put

    B=[[0,1],[0,0]],   e_v=(0,1)^T,   e_x=(1,0)^T.

Fix m>0 and h0>0. Let C(h) be a symmetric positive semidefinite covariance
matrix, locally absolutely continuous on (0,h0], such that

    C(h)>=m e_v e_v^T.                               (GMN1.1)

This is exactly the condition that the total Gaussian convolution can
factor as an independent fixed vertical N(0,m) convolution followed by
another probability Gaussian convolution. Let d(h)>=0 be measurable,
locally integrable away from zero, with

    integral_0^h r^2 d(r)dr <infinity

for every h<=h0. Assume also the endpoint condition

    lim_(h down to0) (1,h) C(h) (1,h)^T=0.            (GMN1.2)

It says that the Gaussian error in the freely transported projection
X+hV vanishes. It holds for the usual shrinking covariances and for
the large sheared-noise family in ROG. It is weaker than requiring all
entries of C to converge.

The transport commutator diffusion matrix for convolution by N(0,C) is

    M(C)=-(B C+C B^T)/2,

where a symmetric matrix A denotes the operator sum A_ij partial_ij.
If the proposed pointwise matrix domination

    M(C(h))+d(h)e_v e_v^T-C'(h)/2 >=0                 (GMN1.3)

holds for almost every h, then necessarily

    m h^2 <= 2 integral_0^h r^2 d(r)dr               (GMN1.4)

for every 0<h<=h0. In particular, (GMN1.3) is impossible if d is bounded
above near zero. More generally it is impossible if d(h)<=D h^(-gamma)
near zero for some gamma<1 and finite D. A coefficient of order at least
1/h is needed in the weighted-average sense of GMN1.4.

## GMN2 — Proof by the transported covariance

Since B^2=0, exp(hB)=[[1,h],[0,1]]. Define

    E(h)=exp(hB) C(h) exp(hB^T).

Rearranging GMN1.3 gives the Loewner inequality

    C'+B C+C B^T <=2d e_v e_v^T.

Differentiation and congruence by exp(hB) therefore yield

    E'(h)<=2d(h)(h,1)^T(h,1)

almost everywhere. In particular E_xx'(h)<=2h^2d(h). Integrate from
epsilon to h and let epsilon decrease to zero. The endpoint condition
GMN1.2 is exactly E_xx(epsilon)->0; the nonnegative integrability
assumption permits the limit. Hence

    E_xx(h)<=2 integral_0^h r^2 d(r)dr.

On the other hand GMN1.1, after the same congruence, gives
E(h)>=m(h,1)^T(h,1), and thus E_xx(h)>=m h^2. Combining the two bounds
proves GMN1.4. If d<=D, its right side is at most 2D h^3/3, impossible
for h<3m/(2D), with the case D=0 immediate. If d<=D h^(-gamma) and
gamma<1, division by h^2 leaves an upper bound
2D h^(1-gamma)/(3-gamma), which tends to zero. This proves all claims.

The exponent threshold is quantitatively sharp for the inequality:
GMN1.4 with d(h)=D/h becomes m<=D. This observation is only a necessary
condition; it does not assert that all other entries of GMN1.3 can then
be made positive or that an entropy proof would close.

## GMN3 — Relation to the exact smoothing commutator

For a centered Gaussian kernel K_C, its velocity moment is

    v K_C=-C_xv partial_x K_C-C_vv partial_v K_C.

Thus

    (partial_t+v partial_x)(K_C*mu)
      =K_C*((partial_t+v partial_x)mu)
             -C_xv partial_xx(K_C*mu)
             -C_vv partial_xv(K_C*mu)

when h is a separate auxiliary parameter. The last two terms have
matrix M(C), checking the sign and the factor one half in GMN1.3.
Auxiliary differentiation of the same Gaussian gives matrix C'/2.
Adding a positive local velocity diffusion coefficient d therefore
produces exactly the matrix in GMN1.3, not a formal unrelated condition.

For the ROG family the total covariance is

    C(h)=2A(h)(-h,1)^T(-h,1)
                      +(m+2kappa h)e_v e_v^T.

It satisfies GMN1.1 and E_xx(h)=(m+2kappa h)h^2->0. The general result
therefore rules out bounded d without inspecting A or its derivative.
The earlier pointwise rank-one null-vector condition d>=m/h+3kappa is
stronger for that particular family and is consistent with GMN1.4.

## GMN4 — Scope and remaining possibilities

The covariance factorization is useful in GLP because a common fixed
vertical Gaussian gives a positive potential-coefficient comparison and
a finite KL budget. GMN shows that retaining this factorization while
making the transported spatial error vanish is incompatible with the
displayed instantaneous matrix domination by a bounded local velocity
coefficient. Changing Gaussian powers, allowing an indefinite auxiliary
flow, or adding a large rank-one velocity noise does not alone avoid
this obstruction.

This statement does not rule out a coefficient that is sufficiently
large in the precise weighted sense, an inequality restricted to the
actual score vectors rather than all vectors, additional non-matrix
terms or signed physical-time cancellations, a different entropy
functional, or a method that does not retain GMN1.1. In GLP the actual
posterior coefficient need not be bounded above; the conclusion here
does not silently replace it by an upper bound that has not been proved.
It establishes a deterministic method obstruction only. The full
projected-occupation and Hölder problems remain unresolved.
