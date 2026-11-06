# A scalar ordered fan compatible with the actual proximal Euler scheme

Date: 2026-11-06. Author: `/root/native_overlap`. Abbreviation: SOP.

Status: **proved elementary auxiliary comparison; audit requested.**
This is restricted to one spatial and velocity dimension. It retains
physical position feedback and the actual proximal Euler selection, but
does not give absolute continuity or overlap of endpoint laws.

## 1. Precise finite-field statement

Let `b>0`, and let `U(t,x,v)` be continuous on the required compact
time/position/velocity region. Suppose it is L-Lipschitz in x there,
uniformly in `(t,v)`. Minimize over the same fixed compact velocity set
`[-V,V]`, or over all velocities if the relevant minimizers stay in this
set. Set

    G(t,x,c)=argmin_v [U(t,x,v)+b|v-c|^2].

Choose any two real offsets `z_1<z_2`, write `delta=z_2-z_1>0`, and
use a common arbitrary center history `r(t)`:

    c_i(t)=r(t)+z_i.

On the same time mesh, choose ANY actual minimizers and perform the
actual spatial Euler flights

    v_(ell,i) in G(t_ell,X_(ell,i),c_i(t_ell)),
    X_(ell+1,i)=X_(ell,i)+h_ell v_(ell,i).               (SOP1)

If `X_(0,1)<=X_(0,2)` and every step obeys

    h_ell L <= b delta,                                (SOP2)

then

    X_(ell,1)<=X_(ell,2)                               (SOP3)

at every step for which the two paths and their compared candidates
remain in the specified common region. The linearly interpolated paths
are ordered too. No uniqueness, differentiability in the center, mixed
derivative `U_xv`, or convexity of U is needed.

## 2. Proof by the two minimizing inequalities

For two sources at the same time write `x_i,c_i,v_i`, with
`c_2-c_1=delta`. Adding the two minimizing inequalities gives

    2b delta(v_2-v_1)
      >= U(x_1,v_1)-U(x_1,v_2)
           +U(x_2,v_2)-U(x_2,v_1)
      >= -2L|x_2-x_1|.                                (SOP4)

Thus, when `x_2>=x_1`,

    v_2-v_1 >= -[L/(b delta)](x_2-x_1).

The next spatial difference is at least

    [1-h_ell L/(b delta)](x_2-x_1)>=0.

Induction proves SOP3. At equal positions SOP4 reduces to the usual
monotonicity of the proximal graph in its center. The additional point
is that the same minimizing comparison controls the small spatial
overshoot of the actual Euler scheme, even with arbitrary x-feedback.

The comparison remains true with a positive lower bound delta for the
center difference rather than a constant difference. A Gaussian bridge
shift `h_t(z_2-z_1)` which vanishes at time zero needs extra initial-time
bookkeeping; no such claim is used below.

## 3. A common independent initial Gaussian center

An independent initial center is permitted by the native scheme. Take

    C_t=Z+sqrt(2) B_t,

where Z is an independent centered Gaussian. At either native anchor,
a fixed winning competitor gives

    D_initial <= U(0,x_i,v_i)+b|v_i-Z|^2,

so its expected initial height is bounded by a fixed constant. The
conditional fresh-increment calculations in NSE and NBG are unchanged;
the increments of B remain independent of the past including Z.

Conditioning on the entire common Brownian history for the purpose of
the deterministic comparison, its initial offset z enters every center
with coefficient one. SOP therefore has no singular small-time gap.
For every finite collection of distinct offsets, condition SOP2 holds
eventually as the mesh is refined at one fixed native field. The local
constant L is allowed to depend on that field: mesh refinement precedes
the native limit in NSE.

For a globally defined bounded-velocity version of the scheme, one can
choose a compatible countable family of offsets and take simultaneous
Euler limits. Their paths are uniformly V-Lipschitz in time and ordered
in their offsets. At rational times and rational offsets take a diagonal
subsequence; time equicontinuity extends to all times. Monotone extension
in the offset then gives, for almost every offset, an ordered family of
limiting paths. At each fixed time the resulting endpoint map

    z -> X_t^z

is nondecreasing. If stochastic compactness introduces auxiliary
selection randomness, retain that common family as part of the
residual random object and sample the independent initial Z afterwards.
The comparison is a property of the jointly retained family; it does
not assert uniqueness of any individual differential inclusion.

This conditioning is a comparison argument, not permission for a path
selector to inspect future Brownian noise. At the mesh level every
offset's selector uses only the common noise revealed up to that step.
In the stochastic limit, Brownian martingale identities are tested
against each finite collection of rational-offset past-cylinder tests.
They pass by the same retained-filtration argument as NSE, and then
extend to the countable family. Measurable monotone limits are adapted
to this enlarged past filtration. Adjoining the independent Z at time
zero preserves Brownian motion and adaptedness of the selected path.

For locally native fields this conclusion is first used with a common
bounded-velocity extension and common compact comparison region.
Individual stopped endpoints need not remain ordered after different
exit times, so one may not replace this qualification by separately
freezing each path. Either compare up to their first common exit or
retain the globally extended family and use the source estimates only
on the original valid region. The actual native source and exit ledger
must still be checked in any subsequent use.

## 4. Relation to the research frontier

NSE21 proves monotonicity of the velocity graph in the center at a fixed
physical fiber. SOP supplies an elementary ordered-family realization
for the actual scalar Euler scheme when the same deterministic profile
is used at the different positions. NUP provides such a common union
profile for the two native anchors. An independent initial Gaussian
center has a finite source-paid initialization cost as just shown.

This is not the deterministic-kernel Brownian averaging theorem BCO or
BTA. The profile evaluated along `X^z` still depends on z and on the
Brownian path through its physical position. A nondecreasing endpoint
map can have flat parts, jumps, or a singular continuous component.
SOP supplies no uniform absolute-continuity modulus for its Stieltjes
derivative and no common target image. NBG's paid center-Hessian work
alone does not furnish either property.

The positive use of SOP would be to integrate the full native source
over this actual ordered fan, rather than assume a generic convexified
flow inherits the height ledger. Obtaining a source-paid image or
Stieltjes-measure estimate for that fan remains an open obligation.

Inputs: `../../2026-11-04-window/core_native_brownian_center_envelope_law.md`
(`15ac751466206b6d6582058b09d1e3eaa28de537`) and its audit
(`a2c053e34eef9ea3d125d9ea1804514f7e12084d`);
`root_native_gaussian_bregman_budget.md`
(`4e800bf771666424f65c879bafbe8883890a53a2`);
`native_overlap_union_profile_energy_ledger.md`
(`41c531a50b51b66026e944c381dbc97957c41284`).
