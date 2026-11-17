# Independent audit of the native positive Fourier sum and short-age test

Date: 2026-11-17 UTC. Reviewer: `/root/audit_pressure`.
Verdict: **NO_GAP_FOUND**, scoped to BFM27 version 1.

Reviewed file:
`notes/joint_current_native_bit_positive_fourier_sum_and_short_age_test.md`
with Git blob **39a1ff4cade45301f1fdc73e7da96d0ac794f923**.
The source version remains unchanged. Section 5 below is a separately
identified reviewer-derived strengthening; it is not attributed to v1.

## 1. Exact conditional algebra and the literal receiver

With S=2I-1 and r(y)=E[S|PX+epsilon Z=y], independent copying of Z gives

    E[S F(PX)]=E[r(PX+epsilon Z)^2]=1-4 E Var(I|PX+epsilon Z).

The test 1-S F is pointwise nonnegative since |F|<=1. Thus the velocity
measure D=E[1-S F;V in dv] is nonnegative and has mass exactly 4B. The
variation norm in BFM3 is the total mass of this positive measure; no
positivity of Xi itself is needed. At the literal product receiver,
independence of the freshly drawn eta velocity factors the SAME scalar
E[S F], yielding (1-4B)eta. The coefficient is nonnegative since
Var(I|Y)<=1/4. This remains homogeneous with original mass M.

The bounded Fejer approximation preserves |H|<=1 before applying the
nonnegative-deficit argument. Its tail error is measured on the same
original cohort. The complete Fourier sum is real by conjugate symmetry;
no claim about the sign or phase of its separate summands follows.

## 2. The actual short-age law

For constant q=kappa, detailed balance for the full ground kernel is

    eta(v) Q(v,v'-v) |v'-v|^(-D-sigma)
       =C g(v)g(v') |v'-v|^(-D-sigma).

It is symmetric in (v,v'), including the full tails. The already existing
conservative constant-row natural construction therefore preserves eta.
The deterministic colored birth positions are compact, and eta is drawn
independently at that original birth. No path selection is introduced.

The total variation comparison in BFM8 is valid because both measures
can be expressed using the SAME terminal velocity V_h. For every bounded
complex test of norm at most one, their difference is bounded by

    E |exp(-i h^(-1) int_0^h e.V_s ds)-exp(-i e.V_h)|.

Cadlag right continuity at zero makes the integrand tend to zero almost
surely. Bounded convergence proves complex-measure variation convergence,
which is stronger than convergence of just the scalar characteristic
function. The eta projection is continuous and strictly positive, so its
minimum on [0,2pi] is positive. Integrating absolute sine on that interval
gives the stated phase-uniform lower bound.

## 3. Actual future and receiving fidelity

For p in [2,D+2sigma), stationarity and Jensen give

    E |PX_t-PX_0|^p <= t^p E_eta |e.V|^p.

The fixed smooth terminal function has disjoint plateaus around the two
birth positions. Conditional Jensen for its actual future conditional
expectation yields BFM13. At the literal receiver, the pre-reset X and I
are left unchanged; the newly independent eta velocity starts the same
translation-invariant full natural law. Its future displacement has the
same moment bound. The triangle inequality therefore gives BFM14 without
conditioning on a favorable receiving velocity or changing a color.

## 4. Scope of the audited conclusion

The identities apply to any actual ordinary prior. The diagnostic proves
that vanishing ordinary and receiving bit errors alone do not force
individual Fourier-velocity phase positivity uniformly down to age zero.
Its age and future horizon both vanish. It is not a fixed-positive-age
native sharp sequence, a counterexample to the target, or a proof that
the desired macroscopic communication estimate is false.

## 5. Reviewer-derived strengthening: scalar Fourier decay coexists with
## an order-one full phase defect

Keep EXACTLY the same constant-row, eta-stationary, two-color law and
future reward. Fix

    2/3<a<1,       h_n=n^(-a),       L_n=n h_n.

The full natural first/second-moment bounds of NVR26 v2 imply

    E sup_(s<=h) |V_s-V_0|^2 <= C h,       0<h<=1.       (BFM-A1)

Here is a direct reconstruction. The coordinate semimartingale is
V_t=V_0+int_0^t b(V_s)ds+M_t with b=L_Q V,
|b(v)|<=C<v>, and tr Gamma_Q(V)(v)<=C<v>^2. Stationarity gives a fixed
second moment. Cauchy--Schwarz for the drift and Doob's L2 inequality
for the square-integrable compensated full-jump martingale give
respectively Ch^2 and Ch. This retains the canonical drift and every
receiving tail.

Consequently

    E |n h_n e.V_(h_n)-n int_0^(h_n) e.V_s ds|
       <= C n h_n^(3/2) ->0.                           (BFM-A2)

If M_(i,n) now denotes the BFM7 measure at this h_n, the SAME terminal
coupling proves the quantitative complex-measure bound

    || exp(in x_i) M_(i,n)
               -exp(-i L_n e.v)eta(v)dv ||_TV
       <= C n h_n^(3/2) ->0.                           (BFM-A3)

The exponent restrictions have distinct purposes: a>2/3 pays the path
error, whereas a<1 makes L_n tend to infinity. It follows that the
scalar spatial Fourier coefficient tends to zero, by the
Riemann--Lebesgue lemma:

    |M_(i,n)(R^D)| ->0,
    ||M_(i,n)||_TV ->1.                                (BFM-A4)

In addition, uniformly in the scalar rotation phi,

    int |sin(phi-L_n e.v)|eta(v)dv -> 2/pi,
    int [-cos(phi-L_n e.v)]_+ eta(v)dv -> 1/pi.          (BFM-A5)

For completeness, both periodic functions have absolutely summable
Fourier series. Their nonconstant modes integrate to Fourier transforms
of the L1 projection eta_1 evaluated at nonzero multiples of L_n.
Riemann--Lebesgue and dominated convergence of the absolutely summable
series give convergence UNIFORMLY in phi. The variation error in
BFM-A3 transfers both assertions to the corresponding real/imaginary
parts of the rotated complex measures. Thus

    inf_phi ||Im[exp(i phi)M_(i,n)]||_TV ->2/pi.         (BFM-A6)

The original ordinary and literal receiving reward errors are still
O(h_n^p), by precisely the proof audited in Section 3. The actual noisy
raw-position deficit can also be made explicit. For a Student observation
with positive tail exponent nu and epsilon_n->0, classification by the
sign of PX_h+epsilon_n Z gives

    B_(epsilon_n)(h_n)
        <= C[h_n^p+epsilon_n^nu] ->0.                  (BFM-A7)

Indeed an error requires either physical displacement at least one or
observation noise of absolute value at least one; use Markov's inequality
and the Student tail. The optimal conditional Brier error is bounded by
this same classifier's squared error. The receiver preserves that exact
position/color deficit. At the receiver its individual Fourier velocity
measure has norm equal to the scalar spatial Fourier coefficient, hence
tends to zero, while the ordinary measure in BFM-A4 has norm tending to
one.

This strengthens the diagnostic in a specific way: ordinary scalar
spatial Fourier decay and the complete positive decoder sum can coexist
with an order-one individual Fourier-velocity complex defect in a full
actual product-start law. The positive-age restriction still fails,
because h_n tends to zero. No macroscopic-age inference is drawn.

Additional source read for this strengthening:
`research/2026-11-16-evening-continuation/notes/root_covariance_normalized_velocity_regression_and_exact_pressure_gate.md`,
NVR26 v2, blob **3201ef28484914371134c38004d526e36dec8ffa**, especially
the full-row first/second moment bounds NVR5. The stationary semimartingale
estimate and the changed n,h_n scaling above are reconstructed here.
