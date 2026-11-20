# The normalized native height source remains after the classical limit

Date: 20 November 2026. Author: `/root/native_challenge`.
Identifier: **HSP34**.
Status: exact recovered-source calculation. It prevents an invalid
source-free use of the new layer-cake estimate; it does not claim a
lower bound on every actual source realization.

## Complete exact sources reread

- ZBU32, `../../2026-11-19-morning-continuation/notes/native_zero_birth_union_source_budget.md`,
  **13364903477669cc33c67f721b252a011b191c57**;
  matching audit **8cdb95cbcb92dc3cb72bc585b2434829d8358900**.
- ZDH32, `../../2026-11-19-morning-continuation/notes/native_zero_birth_drift_preserving_exponential_history.md`,
  **5fcd0ff1ad0dec78abb7b96852d4e9f9d7622c78**;
  matching audit **f0bdedf6d0fd5249df991880470d19b92fd414cc**.
- MAP29, `../../2026-11-18-morning-continuation/notes/native_marginal_anchor_barriers_asynchronous_path_ranges.md`,
  **e9f02d2a93d73c5b5c2eb4af031deccbac603d63**.

The actual original ODP law is used through the exact drift-preserving
premise stated and audited in ZDH. No feedback law is changed here.

## 1. Three source terms with different limits

The exact native anchors obey U(0,z_i)=i and d0(z0,z1)=1. The globally
nonnegative classical fields are

    H_i,j=[i+(1-2i)W_j+G_i+E_j]/alpha,
    G_i(t,z)=B_alpha(z-zbar_(1-i)(t))-1+C_* alpha t,
    B_alpha(z)=exp[alpha ell(d0(z,0))],
    E_j=delta_j+2M_j[chi(v/R_j)+chi(x/R_j)].         (S1)

Here ell is zero in the small core, agrees with log outside its
transition annulus and has a fixed lower bound. It is not identically
zero. The deterministic time correction C_* alpha t is part of
MAP's proof of global future-time nonnegativity, not an approximation
error. MAP obtains it from the full true receiving generator of the
opposite path in future-predicted free-flight coordinates.

On the actual source-valid box, (T+L_q)W_j has error e_j->0. The
nonconstant spatial cutoff is zero there and has no velocity action;
the velocity cutoff has its FULL receiving action bounded by
C M_j R_j^-sigma. The remaining barrier action is O(alpha), uniformly
under every row in the inherited ellipticity range. Consequently

    (T+L_q)H_i,j
       <=A+[e_j+C M_j R_j^-sigma]/alpha.           (S2)

This is ZDH5 divided by alpha. ZBU7 states the same separation as
A_j=C0+(h_j+C_cut M_j R_j^-sigma)/alpha. At fixed alpha, the
classical j limit removes the two terms in brackets. It does NOT
remove A or C0. The two matching audits explicitly preserve that
structural source.

## 2. The surviving contribution can be written exactly

Put zeta=z-zbar_(1-i)(t), and let v_* be the opposite anchor velocity.
The normalized barrier drift at an original sender is

    [(T+L_q)G_i]/alpha
      = (v-v_*) dot grad_x B_alpha(zeta)/alpha
          +L_q B_alpha(zeta)/alpha+C_*.            (S3)

There is no classical index j in these terms. Even at a fixed compact
sender set, their absolute upper bounds are generally order one after
normalization. For a fixed row q and sender, as alpha decreases to
zero, the actual expression tends to

    (v-v_*) dot grad_x ell(d0(zeta,0))
          +L_q[ell(d0(.,0))](zeta)+C_*.            (S4)

The full receiver passage is justified by MAP's domination: small
marks use a uniform second derivative, and large marks use a small
positive power |w|^q0 with q0<sigma. Thus the limiting log-cost
generator is still a full-tail expression. If the actual rows vary
with alpha, S4 is only a fixed-row diagnostic; the uniform O(1)
bound from S3 remains the statement available on those histories.

Nothing here says the drift must attain its structural upper bound
on every state or trajectory. A better SIGNED estimate on S3 could
be useful. What the recovered source does rule out is setting the
entire normalized barrier action to zero merely because the raw W
equation error or the unnormalized O(alpha) action vanishes.

## 3. Consequence for the exact law and layer cake

The stopped original source inequality yields

    limsup_j E H_I,j(t wedge tau_j,Z_(t wedge tau_j))<=A t. (S5)

The literal exit is retained until its separately established j-first
estimate removes it. The statement is not o_alpha(1) at a fixed
positive t. In particular HLC's unweighted height layer-cake term
has the valid physical-time upper bound O(A T^2), not a vanishing
classical-error bound. Its observer-noise term is separate again.

For inverse powers F=(1+tau H)^-p, the first variation supplies the
factor p, so the actual convex birth is O(p A T), as in VSB34. That
is why the native small-power source may vanish while the raw height
first moment does not. For exponential F=exp(-theta H), the same
surviving source is the physical clock A theta in ZDH, which is
handled by its positive time integrating factor. Neither mechanism
changes S5 into a source-free estimate for the height distribution.

The global barrier and its full receiving values may be replaced only
after proving the corresponding new nonnegativity/source theorem.
A bounded receiving-box or a local sign assertion alone does not
authorize deleting the exterior barrier contribution.
