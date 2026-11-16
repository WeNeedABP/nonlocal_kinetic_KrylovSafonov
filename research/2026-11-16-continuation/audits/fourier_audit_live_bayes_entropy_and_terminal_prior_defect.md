# Independent audit of the live Bayes entropy reduction

Date: 2026-11-16 UTC. Auditor: `/root/fourier_extension`.
Verdict: **CHECKED / NO_GAP_FOUND in the finite-rate auxiliary reduction**.
The terminal-prior estimate LBE15 is open. No target closure is audited.

## Exact binding and provenance

This review binds LBE v1,
`../notes/native_live_bayes_entropy_collision_bound_and_terminal_prior_defect.md`,
blob **be9aeab9a924aa015c31f7709c6ef603f539b709**, read in full. The auditor
did not propose or derive the live Bayes variation. The parent and author
discussed it before the request for this independent review, as disclosed
in the source. I previously audited IAA/OAH/HEB; that earlier audit is
`fourier_audit_integrated_anchor_and_one_sided_hinge.md`, blob
**d064b57dbfbea177e3cb63b68dd8547887d09671**.

The exact inherited inputs are OAH v1
**eb2dc051f52601f84d0b8ad0976a5fc6f3d34f87**, HEB v1
**1f9a611696652bb792203a8d526f492b6f70ba13**, and the FCL/GSL/EGLP/GPC/HPC
versions listed in that earlier audit. Their relevant exact-law, finite
rate, original source, hinge, full-tail and terminal-face arguments were
reopened during the preceding review. The present audit independently
reconstructs LBE's new density interfaces, perspective scores, collision
sign, birth term, exit decomposition and conditional implication.

## 1. Finite-rate observed densities and the chain interface

At a source time s with a true anchor T>s, the map

    (e,v_s) -> (x-(T-s)e,v_s+e)

has absolute Jacobian T-s. Both auxiliary e and the literal source
velocity have densities. Conditional on any original source position,
their pushforward is therefore absolutely continuous. Integrating the
positive source, anchor and position measures preserves this property.
The fact that the Jacobian can be small is harmless for qualitative
absolute continuity; no density bound uniform in T-s is asserted.

Between physical jumps the observed transport is Y_x'=Y_v. In free
coordinates (Y_x-rY_v,Y_v), the jump is the common translation (-rw,w),
independent of the latent source, anchor and shear. The natural cutoff
rate is bounded by C_delta uniformly in all physical velocities and
shears. Multiplication by a nonnegative latent rate preserves null
observed mass on a Lebesgue-null set, and integration over marks and
finite histories preserves absolute continuity. This verifies the
live-density assertion without invoking a Markov projection.

For the exit density, the correct map is instead

    (v_s,e) -> (x+(r-s)v_s+sum_j(r-t_j)w_j,
                            v_s+sum_j w_j+e),

whose determinant is r-s. At fixed physical cutoff the finite jump
series has nonnegative measurable history weights, including the
state-dependent rates and survival factors. Conditional on the times
and marks these weights may depend on v_s,e; they do not alter the
null-set argument for a nonsingular affine map. Tonelli and the source
time density then give the exit density. The diagonal s=r has zero
source-time measure. The finite-rate natural process has ordinary
retained jumps and constant velocity between them, exactly as FCL
requires; no omitted compensation drift is hidden in this formula.

The full Student convolution and OAH4 make the integrated birth,
live and exit masses finite, even with unbounded shears. Bounded
cutoff rate gives an integrable L1 collision derivative, and the birth
and exit densities give the remaining integrable L1 terms. Thus the
free-coordinate forward equations admit the pointwise absolutely
continuous representatives needed for the perspective chain rule.
No velocity first moment is required.

## 2. Scores of the clipped homogeneous entropy

Write F(p)=H(eta+chi_0 p)-H(eta), chi_0=1-2eta, and
Phi_eta(z)=(z_0+z_1)F(z_0/(z_0+z_1)). The perspective is concave
and positively homogeneous. Since F vanishes at both endpoints and
is nonnegative between them, Phi_eta is nonnegative and vanishes on
both coordinate axes.

Direct differentiation gives

    gamma_i=-(1-eta)log v_i-eta log v_(1-i)-H(eta),
    v_i=eta+chi_0 p_i,

which agrees with LBE3. As a function of p_i, gamma_i decreases from
chi_0 L_eta at p_i=0 to zero at p_i=1. Hence its two bounds in LBE4
are valid. Euler's identity gives sum_i z_i gamma_i=Phi_eta(z).
These calculations also verify the score at the coordinate axes;
clipping has removed the logarithmic singularity there.

At the origin the perspective is not differentiable, but this causes
no missing chain contribution. For the nonnegative pointwise
absolutely continuous representatives, both coordinate derivatives
vanish almost everywhere on the simultaneous zero set. The chosen
bounded supergradient then gives the correct zero derivative there.
Away from the origin the ordinary chain rule applies. Bounded scores
and the L1 forward derivative justify integration and prove the
absolute continuity of the live entropy R_eta.

## 3. Collision estimate and literal birth injection

At a fixed original path and physical time, the posterior score is
the bounded nonnegative function

    phi_I(e,xi)=gamma_I(p_r(x-xi,v+e)).

It has no hidden anchor argument. A physical receiving jump changes
its velocity coordinate to v+e+w while keeping x-xi fixed. Therefore
it is exactly the test phi_I(e+w,xi) in the frozen ACTUAL parameter
generator a(w)=q(r,x,v,w). There is no replacement by a row at the
sheared reference state.

OAH's same-weight adjoint inequality is
`L_a^G(m/G^2)>=-C m/G^2`. Detailed balance therefore gives

    int m L_a^G phi_I >= -C int m phi_I.

The sign is the reverse of OAH's pure-bit logarithmic upper bound,
because the present score is nonnegative. Summing over the exact
path/source/anchor ensemble gives
`Collision_eta >= -C sum_I int g_I gamma_I = -C R_eta`.
No inverse clipping factor or physical rate remains in this estimate.
Clipping and finite rate justify the integrals before the uniform
hinge bound is applied.

For any live posterior p and nonnegative birth vector b, concavity
and homogeneity give Phi_eta(b)<=sum_I b_I gamma_I(p). This remains
true when the live mass is zero and the specified p=(1/2,1/2) is used.
GSL22/OAH's exact common source kernel gives positive densities of
both birth colors on the same time/phase set. Monotonicity of Phi_eta
then gives the positive integrated injection in LBE9. This is a
birth-flux statement, with no assumption of an already positive live
density on that set.

## 4. Exact exit decomposition and its native payment

Let q be the exit posterior. On the unit simplex Euler's identity
shows that

    sum_I q_I gamma_I(p)-Phi_eta(q)

is exactly the Bregman divergence of the convex function -Phi_eta,
oriented from q to p. It is nonnegative by concavity. Multiplication
by the exit mass and integration prove LBE11 with the stated plus
sign. The outgoing term in the entropy derivative is the score
evaluated at the LIVE posterior, not at the exit posterior. This
distinction is necessary even though both measures have ordinary
densities.

The common native predictor gives a soft binary error at each exit
point. The smaller posterior coordinate is at most that error. The
scalar estimate
`H(q_0)<=m(q) log(e/m(q))`, m(q)=min(q_0,q_1), and Jensen for the
finite exit measure therefore give LBE12 with its actual integrated
error a and mass M_exit. The argument is independent of which color
is represented by U rather than 1-U. The entropy of an independent
Bernoulli exclusive-or gives
`H(eta+chi_0 q_0)-H(eta)<=H(q_0)`, so the same payment applies to
Phi_eta(q), uniformly in eta.

At the true anchor r=T the spatial offset is zero. OAH's full-tail
domination and the fixed-stage FCL limit therefore pay this prediction
error by the native budget. They do not compare the live posterior
with the exit posterior. The algebraic example p=(1/2,1/2), q=(1,0)
has zero exit entropy but score log 2-H(eta)>0, verifying LBE13 and
the exact limit of the fine-face input. It is only a posterior-prior
obstruction, not an actual native construction.

## 5. Timewise gate and surviving conclusion

The exact entropy chain has collision, birth score and negative exit
score. Combining their verified estimates gives

    R_eta' >= BirthEntropy-C R_eta-ExitEntropy-B_exit,eta.

There is no unexplained term from common transport or from an anchor
boundary: the true diagonal is precisely the exit score, and the
source arrival is precisely the birth score. Both endpoint live
entropies vanish because no source is born at the first endpoint and
no live anchor remains at B.

The timewise premise LBE15 gives the stated integrating-factor
contradiction. A vanishing bound on the full nonnegative B_exit is
also sufficient, because the bounded integrating factor changes it
by at most a structural constant. Without such a premise, multiplying
the already proved inequality by exp(Cr) shows only

    int B_exit,eta
       >= exp(-CB) c_eta - int ExitEntropy.

Thus a hypothetical native family with vanishing fine error must
retain positive total exit-prior defect. This is exactly the source's
claimed necessary obstruction and does not establish such a family.

Finally, conditioning the posterior on T changes the collision test.
At fixed xi, a parameter shift e to e+w changes the implicit anchor
from r+xi/e to r+xi/(e+w), whereas an actual physical receiving jump
retains its anchor. The OAH adjoint would therefore no longer be the
literal collision operator. The source correctly leaves this extra
dependence unpaid.

## Outcome

LBE removes the rough reference-row coefficient from the collision
estimate and replaces it with an explicit terminal-prior comparison
problem. The collision lower bound, birth injection, finite-rate
density/chain interface, paid exit entropy and unpaid Bregman defect
survive this review. LBE15 remains open, and no statement for the
unrestricted target or an infinite-rate posterior trace follows.
