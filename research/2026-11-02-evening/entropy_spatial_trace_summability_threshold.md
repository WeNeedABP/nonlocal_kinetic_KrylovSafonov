# What the spatial reciprocal-square-root logarithm does and does not pay

Date: 2026-11-02. Author: /root/entropy_gate.
Status: exact one-variable summability calculation and interface audit.
No new kinetic current bound is assumed or proved by this note.

The new PST5 estimate is a substantive uniform spatial observation trace:

 int_0^T R_X(t,exp(-S))dt<=C[S^(-1/2)+sqrt(alpha)].       (STS1)

It pays SFT's lower conditional-velocity-information face at a polynomial
copied horizon. This note checks whether its exponent also pays the
older current or Minty mass debts. The answer is negative without an
additional estimate; the thresholds below are explicit.

## STS1. The exact risk/debit interpolation threshold

Let r:[S0,infinity)->[0,infinity) be nonincreasing, let ell>0, and set

 e(s)=r(s)-r(s+ell)>=0.

Suppose r(s)<=C s^(-beta) for beta>0. Consider the generic current majorant

 J_gamma(S)=int_S^infinity r(s)^(1-gamma)e(s)^gamma ds,
                         0<gamma<1.                     (STS2)

This is the logarithmic-horizon expression that occurs in OVP/NBM when
their LOCAL current interpolation is actually available for the chosen
observation. Merely knowing a risk trace does not supply that local
interpolation for a different, spatial-only current.

On a block [a,2a], monotonicity and the exact translated-interval
cancellation give

 int_a^(2a) r(s)ds<=a r(a),
 int_a^(2a) e(s)ds<=ell r(a).

Holder's inequality therefore yields

 int_a^(2a) r^(1-gamma)e^gamma ds
      <=ell^gamma a^(1-gamma) r(a)
      <=C ell^gamma a^(1-beta-gamma).                  (STS3)

Summing a=S,2S,4S,... proves a vanishing tail whenever

                     beta+gamma>1,                     (STS4)

with J_gamma(S)<=C S^(1-beta-gamma).

This threshold is sharp if only the stated risk/debit information is
used. Take r(s)=(1+s)^(-beta). The mean-value theorem gives
e(s) comparable to beta ell (1+s)^(-beta-1), and hence

 r(s)^(1-gamma)e(s)^gamma
                       comparable to s^(-beta-gamma).  (STS5)

The integral diverges logarithmically when beta+gamma=1, and by a
positive power when beta+gamma<1. This is a countertest to an inference
from the scalar bounds; it is not asserted to be the risk of the
original sharp kinetic family.

## STS2. Apply the threshold to the new spatial rate

The inherited OVP exponent used by NBM is

 gamma=sigma/(2d+3sigma+2)<1/3.

NBM's FULL-phase sharp-profile trace has beta=1, so STS4 holds and its
microscopic absolute-current summation is already paid. PST's new
SPATIAL-only trace has beta=1/2. It therefore lies strictly BELOW the
threshold for the same OVP exponent:

 beta+gamma<5/6<1.

Even if a stronger square-root interpolation with gamma=1/2 were
proved for the remaining spatial current, beta=1/2 would be exactly
critical. The admissible monotone model r(s)=(1+s)^(-1/2) then produces
the divergent integrand comparable to 1/s. One cannot replace the
current's logarithmic-horizon length by the number of dyadic-logarithm
blocks and drop the factor a^(1-gamma) in STS3.

At the critical equality beta+gamma=1, a refined bound

 r(s)<=C s^(-beta)[log(e+s)]^(-eta)

does yield a finite tail if eta>1. This follows by STS3 and the dyadic
sum int_(log S)^infinity u^(-eta)du. The same explicit monotone model
shows that eta<=1 is not enough in general. For a hypothetical
gamma=1/2 estimate, one would therefore need more than

 [log(1/h)]^(-1/2)[loglog(1/h)]^(-1)

in this particular risk/debit argument. For the actual smaller OVP
gamma, a logarithmic correction alone cannot repair the power deficit.

## STS3. Square summability and telescoping are different tests

On ordinary copied-horizon bands h_j=2^(-j), STS1 only gives limiting
risks r_j<=C j^(-1/2). Consequently the bound on squared risks is
sum_j r_j^2<=C sum_j j^(-1), which is not summable. It does give
summability for powers strictly greater than two.

By contrast the NONNEGATIVE debits e_j=r_j-r_(j+1) always telescope:
sum_(j>=N)e_j<=r_N. Their squared sum is bounded by r_N^2 as well.
An argument paid purely by these debits already has its tail; an
argument involving the risks or a mixed risk/debit factor must use
its real exponent. Calling both objects a square-summable band cost
would conceal the distinction.

At fixed positive alpha, STS1 includes the plateau sqrt(alpha); the
spatial-only risk tends to the ordinary spatial conditional risk,
which need not be zero. Thus no infinite-horizon-in-S integration of
STS1 at fixed alpha is justified without further debit or decay
information. PST's legitimate endpoint conclusion takes the stated
polynomial horizon or the specified alpha-first limit.

## STS4. The pressure measure in the Minty debt is different

EMD's unpaid term, on a fixed threshold strip, asks for control of

 int dt dx dc rho_e^2
     E_post[ |V-V'| |B-B'|(I_c+I'_c)(1+|vbar|) ],       (STS6)

or an explicitly proved signed cancellation before taking mass. Here
B=psi(a_h) is the posterior AGE entropy tag, not the permanent binary
label in PST. Its paid pressure has an additional velocity gap:
rho_e^2 E_post[(V-V')^2 ...].

Even if B were replaced by a bounded binary label, an ordinary spatial
Bayes-risk estimate controls

 int rho_e Var(I|observed x) dx,

with ONE power of rho_e. The same-posterior two-copy mismatch equals
2 Var(I|observed x), but STS6 weights it by rho_e^2 and a velocity-gap
factor. Cauchy--Schwarz against the positive quadratic pressure would
require the additional quantity

 int rho_e^2 Var(I|observed x) dx.

PST does not bound that quantity. Using only the elementary observation
density bound costs a negative power of the spatial smoothing scale,
which no reciprocal logarithm removes. Nor does PST identify or bound
the different AGE-tag difference B-B' on the pressure trace.

Thus the new exponent does not automatically pay a hidden Minty
threshold. A source-sensitive pressure trace, a favorable signed
current cancellation, or a genuinely stronger interpolation remains
necessary. The lower J face paid by PST is retained as a valid completed
interface, with no promotion to the unresolved other faces.

Dependencies checked: PST5 in copy_original_profile_spatial_trace_poisson.md;
NBM3--5 in near_binary_uniform_microscopic_copy_budget_20261027a.md;
EMD2--5 in ../2026-11-02-window/current_entropy_threshold_minty_mass_debt.md.
All summability statements above are derived directly here.
