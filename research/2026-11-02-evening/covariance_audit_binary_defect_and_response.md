# Independent reconstruction of BEM and OVR

Date: 2 November 2026. Auditor: `/root/covariance_tests`.
Verdict: **NO_GAP_FOUND in the explicitly stated auxiliary scopes.**
This receipt does not certify the unrestricted Holder theorem or a positive
structural information-loss lower bound.

Frozen sources:

- `physical_binary_entropy_defect_measure.md`, BEM1--6,
  `7b933e227ccab023df16d8301cfc352ebfca9349`.
- `physical_observation_variance_source_response.md`, OVR1--5,
  `159a21989afd5bfb10c89d7ff5b854475d0e77bb`.

The common selected evolution needed by both notes was independently audited
in `covariance_audit_exact_profile_selection.md`. The finite-proposal score
and its retained continuation term were separately reconstructed in
`covariance_audit_physical_response.md`. No same-time outgoing posterior
trace is silently added to these hypotheses.

## BEM reconstruction

For the actual common future law, B_t=E[I|G_t] is a reverse conditional
martingale. Conditional orthogonality gives both

    E(B_s-B_t)^2=H(s)-H(t)

and the receiving-measure identity

    (b_s^2 mu_s)P_(s,t)-b_t^2 mu_t
       =E[(B_s-B_t)^2 1_(Z_t in .)].

Thus the positive partition source has EXACT mass H(0)-H(T), and the actual
time faces are retained. Multiplying the original smooth martingale problem
on a partition interval by its bounded initial B_s^2 is legitimate under
the selected untagged row. Its generator is bounded for compact smooth
phase tests despite the Borel coefficient.

The replacement estimate is

    int_0^T E|B_(s_pi(t))^2-B_t^2|dt
       <=2 sqrt(T |pi| [H(0)-H(T)]).

It follows by |u^2-v^2|<=2|u-v| on [0,1], Cauchy--Schwarz, monotonicity
of H and telescoping its interval losses. It does not need a time derivative
or continuity of H. This pays precisely the Borel-generator passage.

For the reversed finite martingale, the square identity yields
Q_pi=M_N^2-2 int M_- dM. Since |M|<=1, martingale-transform isometry and
(x+y)^2<=2x^2+2y^2 give E Q_pi^2<=10 L. Multiplying by the physical path
tail event then gives the source-tail bound by Cauchy--Schwarz. The actual
phase moment estimate therefore proves tightness without losing source
mass at infinity. Smooth tests on the CLOSED strip determine the limiting
finite measure uniquely, including possible endpoint atoms.

The I-weighted original law obeys the same row because I is initially
measurable. Subtraction gives the nonnegative risk source with the stated
sign. The bound L<=C alpha follows from least-squares optimality of the
state posterior and the existing sharp-profile predictor estimate. No
instantaneous receiver formula or source-born continuation is needed here.

The source-clock and born-path gaps explicitly left open in BEM6 are now
separately addressed by BQC; that later theorem is not retroactively used
as an assumption in this reconstruction.

## OVR reconstruction

The observation decomposition is the exact conditional total-variance identity:

    q_h-q_h^2/p_h=S_h[b(1-b)mu]+[S_h(b^2mu)-q_h^2/p_h].

The second bracket is nonnegative. Since the selected coefficient depends
on the current untagged phase, conditioning I k on the observation equals
conditioning B_t k. Thus the I and B frozen currents agree EXACTLY, rather
than merely in an L2 approximation.

In free coordinates the incoming variance square is

    p(o-ell)E[k(B-beta(o))^2|O=o-ell].

Expanding around beta(o-ell) produces p j transport and the negative of
the incoming BCI current. The full BEM source is subtracted once, with no
unsupported assignment to a testing annulus. Integrated globally,

    int_0^T T_g(t)dt=V(0)-V(T)-L.

This sign also follows independently from V=H-int q^2/p. The full original
row and both ACTUAL endpoint values are retained. A fixed original-phase
observation would require its transport term; OVR explicitly scopes this
formula to its free-coordinate observation.

For Q_t=E[B_T|F_t], conditional Jensen gives
E|B_t-Q_t|^2<=H(t)-H(T)<=L. SPR3's finite-annulus moderated-observation
stability then gives its O(sqrt(L)) current replacement on the SAME prior
and coefficient. No change of hidden coefficient or physical law occurs.

The accepted/rejected score response is exactly
E[(B_T-B_0)S_T^a]. Its L2 bound is sqrt(L B_A), with
B_A=2 Lambda T nu(A). Taking the predictable sign of the actual branch
response pays its absolute integral. In the pure-initial-label case,
E|B_T-I|=2 E B_T(1-B_T)=2L. The score has jumps bounded by one and
deterministic bracket bound B_A. Its exponential Bernstein estimate and
the density chi/E chi, chi=|B_T-I|, give the displayed rare-error bound
C L[sqrt(B_A log(e/L))+log(e/L)]. The entropy of that density is bounded
by log(1/E chi) because 0<=chi<=1; no coefficient derivatives enter.

These estimates pay a TRUE terminal response. They do not identify it with
the frozen readout increment. OVR5 retains exactly that missing continuation
term and the non-small observation-variance face. CPI and the later full-floor
FFC calibration support this limitation; neither is used to infer failure
of the target theorem or of its normalized two-anchor family.

No mathematical correction was required for either frozen source.
