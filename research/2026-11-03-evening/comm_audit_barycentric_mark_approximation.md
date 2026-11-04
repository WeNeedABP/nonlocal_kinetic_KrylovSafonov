# Independent audit of the centered actual finite-factor construction

Date: 2026-11-04. Auditor: `/root/communication2`.

Audited source: `root_barycentric_mark_approximation.md` (BMA), exact
Git blob **`e144b94527fa310f1678fcc5f351b47e1fc720f8`**, 16145 bytes.
The source was read in full and its hash was checked independently.

Verdict: **NO_GAP_FOUND within the stated auxiliary scope.** The
construction produces an actual new law with a fixed enlarged stable
interval. Its quadratic bounds concern smooth weak tests and smoothed
marginal laws, not absolute pathwise test differences, an exact-profile
transfer, or a uniform finite-factor regularity constant.

## 1. Actual row and the support boundaries

The assumptions used are an existing conservative kinetic law, an
immutable initial bit, no continuous velocity martingale, zero symmetric
velocity drift, and a predictable even multiplier between lambda and
Lambda. The extra random measures and marking variables are independent
of the entire old space and are revealed causally. Thus the old law and
its compensator remain valid in the operational enlarged filtration.

At an old annular mark w, thinning at l/k(w), with l=lambda/2, leaves
the actual common mark compensator l nu. The residual marked
compensator, integrated against the barycentric kernel, is exactly

\[
 \sum_{n,j} b_{n,j}(w')\,dw'
       \int_{A_n}H_{n,j}(w)(k_t(w)-l)\nu(dw).
\]

Adding the complementary-range noises changes the old small and large
rows to Lambda. Dividing this display by nu(dw') gives precisely
BMA8--BMA9, including redistributed output that crosses r or R. No
output mark is discarded at either boundary.

For each nonzero component, both its old shell marks and its output
cube have radius comparable to the center radius. Consequently

\[
 a_{n,j}\le C m_n^d|c_{n,j}|^{-d-\sigma},\qquad
 a_{n,j}b_{n,j}(w')|w'|^{d+\sigma}\le C.
\]

Within a shell the output cubes have disjoint interiors. A fixed output
radius can be comparable to only a structural number of dyadic shell
radii. The sum of the annular components is therefore uniformly bounded,
including near r and R. The baseline is everywhere at least l. Reflection
of hats, cubes and the old row makes the complete new row even. In
particular the claimed interval [lambda/2,C(d,sigma)Lambda] is valid.

Finite old annular activity, a square-integrable added small integral,
and finite added large activity also give a direct pathwise construction
of the conservative new process. Symmetric compensation is compatible
with output crossing the unit truncation boundary: the complete
compensator is even, so the integrated truncation drift is zero. There
is no induced continuous martingale part.

## 2. Conditional cancellation and the charged tail event

The product hat identities give a probability kernel with mean exactly
w for each old mark w. The unchanged baseline choice also has mean w.
After conditioning on the complete old history, old jump times, marks
and coefficient values are fixed. The annular rounding variables are
independent and centered. The added small integral has a deterministic
conditional intensity and is centered. Thus their sum M is a conditional
square-integrable martingale in the additional randomness.

The conditional variance of the annular part depends on the actual old
jump count; no deterministic conditional count bound is needed. Averaging
the count by the old compensator and applying conditional Doob gives

\[
 E\sup_{s\le T}|M_s|^2
  \le C\Lambda T\left(r^{2-\sigma}
                  +\sum_n m_n^2\nu(A_n)\right).
\]

The independently supplied added large noise is independent of M
conditional on the entire old history. This remains true although its
conditional intensity, and therefore its no-jump probability, can depend
on that old history. If A is its no-jump event through T, then

\[
 P(A^c)\le C\Lambda T R^{-\sigma},\qquad
 E[1_A M_t\mid\mathcal G_{\rm old}]=0,
 \qquad
 E[1_A\!\int_0^tM_sds\mid\mathcal G_{\rm old}]=0.
\]

Old large jumps are retained in both paths, so they cancel without a
probability charge. On A the two differences are exactly M_t and its
time integral. The full-old-history conditioning is used only to analyze
the coupling; it is not substituted for the actual operational filtration
when claiming the new compensator.

## 3. Smooth fidelity and observed marginal laws

For a [0,1]-valued C2 spatial test F and a deterministic terminal time,
binary linearity gives

\[
 |F(X^{\rm new})-I|-|F(X)-I|
       =(1-2I)\big(F(X^{\rm new})-F(X)\big).
\]

On A, the Taylor linear term at the old terminal point cancels after
conditioning on the old history, including the bit and the old gradient.
The remainder is bounded by one half of the Hessian norm times the
squared spatial displacement. The preceding second-moment estimate
therefore yields BMA18 with cost

\[
 C\Lambda T R^{-\sigma}
       +C\Lambda\|D^2F\|_\infty T^3 e^2.
\]

The same cancellation applies to the Gaussian density as a function of
its old phase-space center. In rescaled observation coordinates its
Hessian has bounded L1 norm, including mixed derivatives. Integrating
the absolute remainder, rather than taking the absolute value before
cancelling the linear term, gives BMA19 with

\[
 C\Lambda T R^{-\sigma}
       +C\Lambda T e^2(T^2/a_x^2+1/a_v^2).
\]

The complementary event contributes its mass, even though this event is
correlated with the old state before conditioning. Both tags are retained
throughout. The risk transfer follows since each partial derivative of
u v/(u+v) on the nonnegative quadrant is at most one. Smooth densities
with an integrable rescaled Hessian admit the same proof.

## 4. Complexity calculation

For the choices in BMA20--BMA21, put

\[
 a=(d+\sigma)/(d+2),\qquad
 \zeta=d(2-\sigma)/(d+2).
\]

The ratio m(r)/r equals
c_d kappa^{d/(2(d+2))} R^{-zeta/2}, so all shell meshes satisfy the
required small relative-spacing bound. The two identities
2a-sigma=zeta and d(1-a)=zeta imply

\[
 \sum_n m_n^2\nu(A_n)
       \le C\kappa R^{-\zeta}\sum_n\rho_n^\zeta
       \le C\kappa.
\]

Both complementary errors are also kappa. The number of relevant grid
centers satisfies

\[
 J\le C\kappa^{-d/2}R^{d\zeta/2}
                 \sum_n\rho_n^\zeta
   \le C\kappa^{-d/2}R^{d(2-\sigma)/2}
   = C\kappa^{-d/\sigma}.
\]

The positive exponent zeta makes the dyadic sum geometric, so no extra
logarithmic factor occurs. Short end shells only decrease their volume
and are covered by the same center-count bound. The bounded overlap in
the output variable gives the claimed factor norm
R_H <= C sqrt(1+J) <= C kappa^{-d/(2 sigma)}.

## 5. Remaining scope

The factors in the actual new compensator are predictable history
factors. As in the already audited MRA interface, conditioning their
vector occupation measure on the new state yields the exact finite-
factor weak forward equation. This does not establish a common
state-only compensator for the two tagged path laws. No new sharp U
martingale or sharp receiver-energy ledger is claimed.

Finally, the finite-factor occupation and communication constants may
depend on the growing factor norm. BMA's explicit complexity/error
relation does not itself pay those constants. The main mathematical
target therefore remains open after this auxiliary construction.
