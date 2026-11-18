# Full interval risk: a threshold identity, additive-row monotonicity, and the conditional Gaussian clock

Date: 2026-11-18 UTC. Author: `/root`.
Identifier: **RLC28**, version 1.
Status: exact auxiliary identities and an explicitly conditional clock transfer.
No general measurable-row current inequality is proved here.

## 1. The same bounded coordinates and decision set

Let a finite positive population mu carry phase z and coordinates

    0<=u_i<=delta, u_0 u_1=0, i=0,1.

Fix delta<ell<2delta and write e=2delta-ell>0. At an output y of a
positive Gaussian observation kernel, let mu_y(dz)=g_Gamma(y-z)mu(dz).
The full interval risk is

    B(y)=min_(c_0+c_1=ell, ell-delta<=c_i<=delta)
           int [(u_0-c_0)_+ +(u_1-c_1)_+] dmu_y.       (RLC1)

All statements use this actual population. They do not replace it with a
pair of sources, an independently resampled label, or a receiver optimizer.

## 2. Exact threshold layer identity

Define, with strict inequalities (the endpoint convention is immaterial
to the following Lebesgue integral),

    M_i(c,y)=int 1_(u_i>c) dmu_y.

Then

    B(y)=int_(ell-delta)^delta
                    min(M_0(c,y),M_1(ell-c,y)) dc.    (RLC2)

Proof. Put C_i(c)=int(u_i-c)_+ dmu_y. The layer formula gives
C_i(c)=int_c^delta M_i(r,y)dr. Hence, for every permitted c,

    C_0(c)+C_1(ell-c)
       =int_c^delta M_0(r,y)dr
          +int_(ell-delta)^c M_1(ell-r,y)dr.

The first tail M_0(r,y) is nonincreasing in r, while the second tail
M_1(ell-r,y) is nondecreasing. At any crossing, allowing their one-sided
values at an atom, the latter is the smaller function to the left and
the former is the smaller function to the right. The displayed objective
is therefore minimized precisely at such a crossing and equals RLC2.
The endpoint cases follow by the same monotonicity. This proof includes
atoms and does not require an output density beyond the stated kernel.

The identity is compatible with IKT28's balanced tail KKT condition.
It is NOT a decomposition into independently evolving two-source laws.
The threshold indicators 1_(u_i>c) need not be submartingales. Their true
crossings and distributional label derivatives remain in a differentiated
version of RLC2. Discarding them would change the full interval current.

## 3. Finite-step monotonicity for an additive phase increment

Here is an exact special-row theorem that isolates the variable-row issue.
Let (Z,U) be an arbitrary initial state, and let W be independent of it.
Let N be independent Gaussian observation noise, also independent of all
transition randomness. Suppose

    Z'=Z+h(W),
    E[U'_i | Z,U]>=U_i, i=0,1.                       (RLC3)

The transition U' can depend arbitrarily on Z,U,W and additional randomness
independent of N. It need not be independent of the phase increment. The
coordinate values and allowed decisions are bounded as in section 1.
Use the same observation noise before and after the transition. Then

    inf_c E loss(U',c(Z'+N))
                   >=inf_c E loss(U,c(Z+N)),          (RLC4)

where loss(u,c)=sum_i(u_i-c_i)_+ and c takes values in the same convex
decision set from RLC1.

Proof. Revealing W to the new observer can only decrease the left risk.
Take any admissible decision c_W for that more informed observer and set

    d_W(y)=c_W(y+h(W)),  Y=Z+N.

Condition on Z,U,N and apply joint convexity of loss in (u,c) to the
remaining transition randomness. Independence of W from (Z,U,N) makes

    bar d(y)=E_W d_W(y)

an admissible decision depending only on y, rather than on the hidden
initial state. Coordinate monotonicity of loss and RLC3 give

    E loss(U',d_W(Y)) >= E loss(U,bar d(Y))
                               >=inf_c E loss(U,c(Y)).

Taking the infimum, or using epsilon-minimizers, proves RLC4. No optimizer
uniqueness, density of the initial population, or differentiability of the
label coordinates is used.

In the free kinetic chart, a state-independent additive jump law over a
fixed time interval has this form: W can encode the entire driving noise
path and h(W) its integrated phase increment. Actual bounded coordinate
submartingales supply RLC3. This proves nonnegative complete frozen-noise
current in that special law when its derivative exists.

For a general state-dependent row, the driving increment distribution
depends on the hidden initial state. Then the averaged decision bar d
need not be a function of the old observation alone. That is the exact
step at which this proof stops. RLC4 gives neither a quantitative source
score reserve nor permission to replace the declared SBR law by an
additive law.

## 4. Loss domination and the Gaussian score clock

For EVERY permitted decision and EVERY disjoint coordinate pair,

    0<=loss(u,c)<=e.                                  (RLC5)

Indeed at most one coordinate is positive, and u_i-c_i<=delta-(ell-delta).
At the true zero-feature receiver this loss is exactly zero. Normalize
the risk by E=int B(y)dy/e. For a legitimate current optimizer c(y), its
positive loss-weighted source/output measure is

    d omega=e^(-1) loss(u(z),c(y))
                          g_Gamma(y-z)mu(dz)dy.       (RLC6)

Its mass is E. If mu has mass at most one, RLC5 gives domination by the
unweighted source/Gaussian experiment. With physical injection L_s, set

    A=L_s^T Gamma^(-1)L_s, kappa^2=tr A,
    a=L_s^T Gamma^(-1)(y-z), M_b=int|a|^b d omega.

Exactly as in FLC28,

    int exp(|a|^2/(4kappa^2))d omega<=sqrt(2),
    M_2<=C_sigma kappa^(2-sigma)[log(4/E)]^(1-sigma/2)
                  M_sigma+C kappa^2 E.              (RLC7)

These are valid for any permitted optimizing selection; they do not
differentiate it. The normalized interval risk is at most 1/2 by the
balanced tail formula, so log(4/E) is uniformly positive when E>0.

At a point where the envelope derivative is legitimate, the Gaussian
copy term along Gamma'=-v L_s L_s^T is exactly

    -(v/2)(M_2-kappa^2 E).                           (RLC8)

Here the SAME selection must be used in the complete native derivative
and the copy derivative. One must not minimize the two directional terms
separately. At nonunique decisions or label kinks, a full proof must use
the corresponding envelope directional derivative, or a justified convex
regularization and limit. The following implication explicitly includes
that requirement rather than assuming it away.

Suppose a complete general-population current theorem establishes

    J>=c_*M_sigma-C_*kappa^sigma E-dD/ds              (RLC9)

with structural positive c_*, finite C_*, all physical receivers, all
label corners, and a common legitimate optimizing selection. Equivalently,
the lower bound can be uniform over all active selections or proved under
a regularization whose full derivative and zero receiver limit are kept.
Then RLC7--8 give precisely FLC28's differential inequality. Its explicit
logarithmic Gramian, interpolation bootstrap, integrating factor and
weighted condition on D apply with changed harmless numerical constants.
The conditional lower bound is

    E(T-r)>=c exp[-C(log(eT/r))^(2/sigma)].           (RLC10)

This implication assumes RLC9. OIC28 proves its two-source snapshot scope,
not the general evolving-population premise stated here.

## 5. Coarse and fine faces for this normalized interval risk

Use the actual SBR/BSH common population and original compact priors.
Take ell=(2-eta)delta with one fixed eta in (0,1), so e=eta delta.
At the initial anchors the expected coordinate error from the ideal
(delta,0) or (0,delta) is O_H(alpha). The loss is coordinatewise Lipschitz
with constant one, hence the integrated normalized risk error is
O_H(alpha/e). For the ideal labels the risk is e times the Gaussian
overlap of the two original phase priors. The coarse Gramian/horizon
choice from FLC28 therefore gives a positive normalized lower bound.

At the fine face, any good latent set on which at most one coordinate
is present has zero loss for an admissible decision: give the present
coordinate threshold delta and the absent one threshold ell-delta.
The actual raw-field support gap and anisotropic covariance estimate in
FLC28 ensure this condition. RLC5 bounds all remaining loss by e times
the bad Gaussian mass. Thus the fine upper bound is the same Gaussian
tail as in FLC28. True zero-feature exits add no new receiver term.

Consequently a full theorem RLC9 with its exact weighted error condition
would close this interval-risk route. The unresolved item is specifically
the current for several endpoint heights under the actual state-dependent
outward row, including KKT pivot births. The threshold identity alone,
additive-row monotonicity alone, and two-source tests do not establish it.

Sources inspected: IKT28 v1 `0a198ac6b3e9c6d9287ebe4e779022cd0bef0828`;
OIC28 v1 `fc03d505f744b2256b97706c4003babb44bb4435`; FLC28 v2
`293c164493fe52c2a5ad313c9d32cfc1dc6e42a0`; SBR28 v1
`9cebeda3f0951d201b2f6ed53ee7a56c8be97306`.

Fixed research deadline: 2026-11-18 04:39:15 UTC.
