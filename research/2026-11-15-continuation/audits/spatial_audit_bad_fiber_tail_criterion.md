# Independent audit: actual bad-fiber mass criterion

Date: 2026-11-15 UTC. Auditor: /root/spatial_trace.

CANDIDATE_VERSION:
research/2026-11-15-continuation/notes/alternate_bad_fiber_tail_compensated_integrability_criterion.md,
BFT version 1, exact Git blob 339731bd3e88a546ccd84b1d0ffb280cca129b25.

REVIEW_MODE_AND_ACTUAL_PROVENANCE:
An actual separate worker read the entire frozen candidate, rechecked
its use of the previously independently audited FPI tensor estimate,
reconstructed both optimizations and the weak-limit passage, and read
the full exact WVP source and its matching audit. This is a written
mathematical audit, not formal verification or an external expert review.

SCOPE_CHECKED_AND_NOT_CHECKED:
BFT4 and its zero-defect / asymptotic absolute-continuity consequences
under the stated actual bad-fiber premise BFT2. That premise is not
proved for the native law. No two-color overlap, native same-field
trace, or target regularity conclusion is certified.

VERDICT: NO_GAP_FOUND within the stated conditional scope.

ISSUES: No correction requested.

## 1. Measurable deficit and actual complete tensor

The map (pi,e,c)->pi{|e.v-c|<=r} is upper semicontinuous for weak
probability convergence and converging parameters: it is the mass of
a closed set under the product of pi with its parameter point mass.
On the compact sphere and a compact center range its maximum is upper
semicontinuous; taking an increasing countable union of center ranges
gives a Borel supremum. Thus a Borel conditional probability kernel
gives a measurable b_r as required.

FPI at 33dc01e04581a0e1cd37b03fe72d82fba0ddb18b, independently audited
at 4c9379ddb686d17182e79f9036b666c10a027c45, applies to the COMPLETE
cutoff tensor before any spatial-fiber set is selected. Its componentwise
row-divergence estimate gives the displayed R^(1-beta) growth after
raising the determinant density to (d+1)/d. The actual initial/source
and true final endpoints remain in that estimate, as does the full
original velocity generator. H=1+Lambda T+K_beta has the correct scope.

The same cutoff argument applies at beta=sigma only when the stated
moment budget is actually finite. The source correctly does not infer
that critical moment from stable tails. At beta=1, automatic finite
moments require sigma>1, exactly as stated.

## 2. Good-set determinant and no differentiated indicator

On b_r>=eta, every directional affine slab leaves at least eta mass
outside. Removing velocities outside B_R loses at most eta/2 on the
second good-set condition. The normalized chi_R-weighted conditional
law therefore has covariance at least eta r^2/(2m_R) times the
identity, with m_R>=1-eta/2. Its unnormalized block determinant is

    det A_R=m_R^(d+1)det Cov_cutoff
                      >=m_R(eta r^2/2)^d>=c_r eta^d.

This checks BFT7 including the power of m_R. Since the complete
determinant-root measure has an L^((d+1)/d) density, its positive
multiplier on the good set removes any singular part of mu there.
The good-set restriction occurs only after that conclusion; no hidden
derivative of an indicator, killing measure, or new source enters.

The determinant lower bound gives an integral bound on the good-set
spatial density to power (d+1)/d with factor eta^(-1). Taking the norm
and applying Holder gives precisely eta^(-d/(d+1)) and the R power
d(1-beta)/(d+1) in BFT8.

Markov applied to the ACTUAL conditional tail yields the additional
bad mass 2K_beta eta^(-1)R^(-beta). Adding the hypothesized b_r bad
mass gives BFT6 without a change of population.

## 3. Both optimizations and exponents

With R=(eta |E|)^(-1/(d+beta)), the tail term is

    eta^(-1)R^(-beta)
       =eta^(-d/(d+beta))|E|^(beta/(d+beta)).

Substitution in the good-set term gives the SAME powers, because

    d/(d+1)+d(1-beta)/[(d+1)(d+beta)]=d/(d+beta),
    1/(d+1)-d(1-beta)/[(d+1)(d+beta)]=beta/(d+beta).

Balancing eta^theta with that term gives
eta=|E|^(beta/[(d+beta)theta+d]) and the announced
kappa=beta theta/[(d+beta)theta+d]. Also

    1/(1-kappa)=1+beta theta/[d(theta+1)].

For positive epsilon, increasing eta to at least
epsilon^(1/(theta+q)) only decreases the volume term. The threshold
cost is bounded by the sum of its volume choice and its defect choice,
and epsilon eta^(-q)<=epsilon^(theta/(theta+q)). This includes q=0,
where the defect is linear. If either threshold exceeds one half, the
corresponding right-side term is bounded below by a positive structural
constant, so the finite total occupation mass pays that range after
enlarging C. The same observation handles epsilon>=1.

For null sets, first sending R to infinity at fixed eta removes only
the actual conditional velocity tail. The determinant inequality already
gives zero measure on the good set. Taking eta to zero when epsilon=0,
or taking its defect choice when epsilon>0, proves the claimed singular
mass statement. No assumption of a density is made before this step.

The resulting set inequality yields the weak L^(p_*) bound by applying
it to high density superlevel sets. Low levels are controlled by the
finite total occupation mass. Strong local L^p for p<p_* follows by
the usual layer integral; no strong endpoint is claimed.

## 4. Weak limits and the remaining native premise

For a uniformly bounded sequence with epsilon_n tending to zero,
Portmanteau on open sets gives

    mu(O)<=liminf_n mu_n(O)<=C |O|^kappa.

One first uses sets of volume at most one, or enlarges C using total
mass for the other finite-volume sets. Outer regularity of Lebesgue
measure then gives the same bound for Borel sets and in particular
absolute continuity of the limit. A vague Radon limit can be handled
first on relatively compact open sets and then by exhaustion. No
mass conservation at infinity is needed for that local conclusion.

A positive average of b_r indeed supplies some threshold eta and,
after choosing R large enough, a positive good portion whose projection
is absolutely continuous. It does not control the rest of the mass.
Likewise two separately absolutely continuous colors need not overlap.
Both distinctions are explicitly preserved in BFT.

The full WVP source 27e52adeddb792386f171ec2e2f4fda440e605af and its
matching audit e83e2abda517b020ad856dc2cfc1fbada7c8132e retain the
signed term -2 rho_r C_r:grad b_r and bound it by a cubic spatial
regression defect. They do not supply BFT2. BFT's historical comparison
and unproved native-error placeholder are therefore correctly scoped.
