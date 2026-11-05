# Audit of the near-extremal entropy-boundary gap

Date: 2026-10-26. Reviewer: `/root/alternative_analysis`.
Candidate: `near_extremal_entropy_boundary_gap_20261026b.md`.
Frozen Git blob: `f6936c1532288f2f5ee5a8e4830979e04d048ea3`.
Verdict: **NO_GAP_FOUND** in the stated rectangle-boundary lower bound,
finite signed passive limit, and necessary actual-production conclusion.

Provenance: the reviewer authored LUC/DCF and audited SCM; root authored
EBG and NCL. This report independently reconstructs EBG's Gaussian and
boundary estimates, while using those established interfaces with their
explicit original-law and hidden-flag scope. It is not a fresh blind audit
of all dependencies or a proof of the remaining target claim.

## EBA1. The initial quadratic information estimate

For fixed Sigma, let J be the equiprobable binary atom indicator and put
p(O)=P(J=1|O). Then E[b|O]-E b=(b_1-b_0)(p(O)-1/2), with slope at most
one. Pinsker against the prior Bernoulli law gives
E(p(O)-1/2)^2<=C I(J;O). If Q is the Gaussian at the midpoint of the two
means, the relative-entropy chain rule gives

    I(J;O)<=one half sum_i KL(N(z_i,Sigma)||Q)
           =one eighth (z_1-z_0)^T Sigma^(-1)(z_1-z_0).

The entropy of the bounded label also bounds its posterior variance by a
constant. This proves EBG2.1 with the QUADRATIC Mahalanobis distance,
not merely the linear translation/total-variation distance. The distinction
is essential to the ensuing copied-horizon integral.

SCM scaling yields, after the fixed positive amplitude average,

    E separation^T Sigma_h^(-1) separation
      <=C[r^(2+2sigma)h^(-2-2/sigma)+r^2h^(-2/sigma)].

Concavity of min(1,x) permits averaging before the truncation. Splitting
at h=r^sigma gives the required exact orders:

    int_(r^sigma)^1 r^2 h^(-2/sigma)dh<=C r^sigma,
    int_(r^sigma)^1 r^(2+2sigma)h^(-2-2/sigma)dh<=C r^sigma.

Both exponents exceed one because sigma<2. The lower interval costs at
most r^sigma. There is no sigma=1 logarithm and no positive covariance
moment is used. Only the inverse first moment of C_1 enters.

The two actual color means are within delta of 1/2 at times zero and T,
by NCL's SAME continued-phase reset construction. Jensen therefore gives
the horizontal-edge lower bound -C delta-C r^sigma without a density or
overlap assumption on the terminal phase prior.

## EBA2. The fixed-horizon Gaussian blur is uniform in actual cutoffs

The velocity maximal estimate is valid for the continued hidden-flag law:
split its predictable even kernel at a fixed fraction of eta. Large jumps
have total rate <=C eta^(-sigma); the remaining zero-drift martingale has
bracket expectation <=C T eta^(2-sigma). Counting and Doob give
P(sup|V|>eta)<=C T eta^(-sigma) from the stated small initial velocity.
No velocity first moment, independent-increment property of the ORIGINAL
state process, or finite residual cutoff rate is assumed.

On the good event |Y_t|<=eta/4+T eta and hence |Z_t|<=C eta. Conditional
on the independent C_1, Gaussian translation is bounded in L1 by
min(2,C||C_1^(-1/2)|| |Z_t|). The good part costs C eta by an inverse
half-moment; the bad part costs C T eta^(-sigma). Keeping I fixed first
and then averaging is legitimate because the copied covariance is
independent of both branches and their continued actual phase laws.

For the hypothetical latent color I, the joint state/colored reference
is (g,g/2). Its entropy is 1/4. The perspective L1 Lipschitz estimate
gives EBG3.3 for that color, and replacing I by b costs <=2E|b-I|<=2delta
on the SAME phase law. Neither I, the dead flag nor actual clock events
are revealed to the observer. Only the independent copied covariance is
revealed, as in the definition of u.

The ordering of constants is noncircular: choose eta small, then T_*>0
small enough for T_* eta^(-sigma), the geometric exit probability and the
core/time margins, then r_* small enough for the two initial-coordinate
bounds. All these choices use structural quantities. To obtain the final
strict positive production one may reduce r_* further and impose a small
delta after T_* is fixed.

## EBA3. Lower trace, exact rectangle limits, and source conventions

NCL/LUC's trace is E[(E[b_t|Z_t])^2], not E b_t^2. Its deficit from the
latter is <=P(rho<=t), since a common bounded phase function equals b
on the alive core. Consequently the copied h=0 edge is at least
1/2-2delta-P(rho<=t). The actual geometric exit rho is distinct from
the cap rho wedge T. No cap-at-T dead flag or arbitrary source-stop
probability is silently included in the C_exit T estimate.

The gap between 1/2 at that edge and 1/4 at copied h=1 therefore leaves
a structural positive multiple of T after the separately chosen errors.
Bounded convergence justifies integration of the lower-edge limit in t.
The horizontal edge converges simply because u is bounded on a finite
h interval. All four rectangle edges remain present.

LUC's paid error is a single consistently defined finite signed measure
on the FULL copied range (0,1), not an unrelated error chosen separately
for each h_0. Its total variation is bounded by
C sqrt(T delta)+C delta. Restricting this same measure to [h_0,1] gives
a genuine finite limit as h_0 decreases. The exact positive-h rectangle
identity then forces a finite SIGNED limit of the complete passive
residual, and subtraction of the possible paid error gives EBG1.2.
There is no assertion of absolute integrability of separate microscopic
Hessian, diffusion or first-variation contributions at h=0.

The nonnegative insertion part has its own finite fixed-prior amplitude
telescope bound at each physical t; integrating t preserves it. Thus it
can be subtracted to obtain a signed first-variation limit, but its sign
cannot be deleted from the combined residual when seeking an upper bound.

The fixed log-amplitude average is normalized throughout EBG. If raw LUC
averages are used instead, both boundary and passive residual are multiplied
by W, a fixed structural factor, and the same conclusions hold after
adjusting constants.

## EBA4. Cutoff independence and exact remaining obligation

The constants in the Gaussian estimates, maximal estimate and paid-error
bounds use only the retained stable ellipticity, dimension, sigma, core
margins and amplitude interval. Individual classical derivatives occur
only in the original SCI consistency contribution already inside delta;
no derivative estimate is used to choose r_*, eta or T_*.

For sufficiently small structural r and delta,
C r^sigma+C sqrt(T delta)+C delta is less than the positive cT gap.
This forces positive production by the ACTUAL combined passive residual.
It supplies no upper estimate for that residual. The known frozen-prior
obstructions are therefore compatible with, rather than disproved by,
the result. A same-time exclusion, its time/scale bridge and the complete
Euclidean Holder conclusion remain unproved here.

No amendment of the frozen EBG candidate is required by this audit.
