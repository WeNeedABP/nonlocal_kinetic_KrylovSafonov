# Audit of the joint-scale finite-birth logarithm

Date: 2026-11-02. Auditor: `/root/stable_diagnostic/audit_entropy`.
Source: `stable_diagnostic_joint_scale_birth_obstruction.md`, blob
`64038ef210c977291efac438407e3a597afc2cf6`.

**Verdict: NO_GAP_FOUND in JBO1--3's observation-budget scope.** This
is a static capped source calibration, not a construction of an actual
lower-active source law.

For the degree-three density, p_R(RU)>=c_M R^(-d) on |U|<=M,
whereas p_R(w+RU)<=C_w R^3 for fixed w!=0 and small R. Hence the
old-to-receiving density ratio on that set is O(R^(d+3)). With
R=h^(1/sigma), sigma<2, this is o(h). The exact denominator contains
the h receiving atom, so r_h>=1/(2h), while h nu_h<=mu_h gives the
matching cap. Dividing by log(1/h), then sending M to infinity,
proves the claimed limit one. No uncapped infinite entropy is used.

JBO1 correctly keeps the actual receiving finite-A state test distinct
from the bounded incoming running-source value. Its moderation bound
is an upper budget, and JBO2 demonstrates that its logarithmic scale
cannot be removed for arbitrary capped observed pairs. It does not
assert that this calibration is attained by the specific actual
source in the unresolved target.

There is a useful exact strengthening of the static conclusion. The
INCOMING test average obeys

    int p_R(v) log(1+r_h(v))dv
       <=int p_R(v)r_h(v)dv<=1/(1-h)<=2.

Therefore the actual jump-test difference

    int p_R(u)[log(1+r_h(u+w))-log(1+r_h(u))]du

also has ratio tending to one when divided by log(1/h). The large
receiving average is not canceled by an equally large incoming test.

The same calibration extends to a block-diagonal FULL-PHASE Student
observation with A_h=diag(S_h^2 I_d,R_h^2 I_d), for arbitrary S_h>0,
including S_h=h R_h. Place both latent atoms at the same spatial
point. In whitened coordinates their displacement is (0,w/R_h).
On a fixed bounded whitened receiving set, the old-to-receiving
kernel ratio is O(R_h^(2d+3))=o(h). The cap and the preceding incoming
bound are unchanged. Thus its receiving and jump-difference tests
have the same asymptotic log(1/h), with the full covariance geometry
explicitly retained. No Student temperature is revealed.

JBO3's scope is also correct: shrinking the accepted jump to the
observation scale changes the fixed transverse source and erases
its nonzero raw displacement. A replacement scaled-source argument
would be needed; this audit supplies none.
