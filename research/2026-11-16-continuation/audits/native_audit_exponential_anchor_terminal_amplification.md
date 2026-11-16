# Audit of exponential anchor weights and terminal amplification

Date: 2026-11-16 UTC. Reviewer: `/root/native_current`.

**CANDIDATE_VERSION:** EAW26 v1,
`../notes/exponential_anchor_weights_and_terminal_amplification.md`,
Git blob `cfef6439df0e42b31a5658119e82f53656ee3f51`.

**REVIEW_MODE_AND_ACTUAL_PROVENANCE:** separate-worker written
reconstruction. The author proposed and wrote the exponential-anchor
calculation. This reviewer discussed compact-shear and endpoint issues
with the author before receiving the frozen note, and authored some
of its OAH/LBE inputs. This is not a blinded audit, independent review
of those inherited inputs, or formal verification.

**VERDICT:** CHECKED / NO_GAP_FOUND in the exact auxiliary weight,
finite-rate flux ledger, and scalar amplification obstruction. No
native terminal-prior estimate is claimed or supplied.

## 1. Convexity and exact positive superposition

For b=beta xi and e>0,

    d^2/de^2 [e exp(-b/e)] = b^2 e^(-3)exp(-b/e)>=0.

Subtracting e exp(-beta B), with the common exp(-beta r) factor
included in the first term, preserves convexity. The zero of the
bracket is e=xi/(B-r). Its right derivative after taking the positive
part is beta(B-r)exp(-beta B)>0. The extension is identically zero
to the left of the hinge, so its distributional joining atom is
nonnegative. At xi=0 the profile is an ordinary positive linear
hinge. OAH's uniform hinge-superposition estimate therefore applies.

I also integrated EAW3 directly:

    int_T^B beta^2 exp(-beta a)(a-T)da
      =exp(-beta T)-exp(-beta B)
                         -beta(B-T)exp(-beta B).

Adding the displayed linear term gives the desired weight exactly.
For T>=B all positive parts vanish. In the actual source ensemble,
T is later than its source, so only the bounded physical interval
contributes. This representation preserves every true source-to-anchor
cohort and does not invent an early terminal face.

The coarse source restriction has a positive minimum for this fixed
weight on the old late compact interval. The true fine face is still
r=T, and its bounded fixed weight is paid by the inherited time-
integrated velocity smoothing. Constants may depend on beta; no
uniform source floor as beta tends to infinity is asserted.

## 2. Flux sign, moments and the entropy balance

For the offset-age vector n^a and its extra-e version n^(a,1),

    partial_a n^a=partial_y n^(a,1).

Integrating against omega(r+a), the upper endpoint vanishes and the
lower endpoint is minus the actual exit vector. Since

    -omega'(r+a)=beta[omega(r+a)+exp(-beta B)],

the exact identity is

    partial_y G^(1)=-l+beta G+beta exp(-beta B)A.

The sign of both positive terms on the right is correct. A stronger
fixed tail p>4+sigma makes e pi dominated by a stable density, so
the extra-e vector is integrable under the exact Student prefix
weight. Each remaining vector has finite mass. At positive cutoff
the same source-history Jacobian argument as LBE gives the densities
needed for the Sobolev chain; distributional integration by parts
also retains all boundary measures before invoking that chain.

Subtract the literal ExitScore from the exact live entropy derivative,
use Euler homogeneity to identify sum_i G_i gamma_i as Phi_eta(G),
and substitute the preceding identity. This gives precisely EAW5,
including minus beta R_eta and minus beta exp(-beta B)AScore.
There is no running clock term: omega depends on fixed T. This
distinguishes EAW from EOF's running exp(-kappa xi) modification.

## 3. The integrating factor restores the full terminal debit

For a unit cohort born at s,

    a(r)=exp(-beta r)/beta
          -exp(-beta B)[1/beta+B-r].

Direct differentiation gives a'=-omega and
omega=beta a+beta exp(-beta B)(B-r). Hence

    [exp(beta r)a(r)]'
         =-exp(beta r)beta exp(-beta B)(B-r).

Since a(B)=0, integration proves EAW6 with equality. Thus the
apparently exponentially small coefficient accounts for the entire
initial weighted mass after the integrating factor required by the
same ledger is applied. This is a decisive check against coefficient-
only smallness. It does not assume or prove a native sharp family.

For a constant color posterior, homogeneity multiplies this scalar
identity by a fixed entropy. Such a calibration need not satisfy
native fine fidelity, exactly as the candidate states. An additional
collision loss cannot justify discarding the surviving entropy-
weighted AScore merely by inspecting exp(-beta B).

No revision was requested for the frozen version. The new anchor
weight is legal, but its exact upper-anchor information term still
requires a separate native estimate.
