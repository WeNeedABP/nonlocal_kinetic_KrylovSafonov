# An actual space-time receiving component for autonomous scalar amplitudes

Date: 2026-11-02. Author: `/root/direct_contact`.
Status: new proper-class theorem and a buffered oscillation consequence;
self-checked, independent audit requested. This does NOT cover arbitrary
measurable rows, or scalar amplitudes depending on x or physical time.

Consider the actual velocity transport X'=eps_tr V, where
eps_tr is either +1 or -1, and the scalar velocity row

    K(v,w)=a(v)|w|^(-d-sigma),
    0<lambda<=a(v)<=Lambda<infinity,

where a is arbitrary Borel. The forward spatial convention is eps_tr=+1;
backward physical age for the equation T f=L_K f+h uses eps_tr=-1.
The new step is to stop at an actual finite
channel jump and keep PHYSICAL AGE as an output coordinate. No residual
future is reused after changing a mark in the physical process.

Historical scope: the repository already has the broader
`research/2026-10-28-continuation/position_independent_exact_holder.md`
(XIH), and the one-affine-coordinate ASC theorem. Their older closure
uses the separately audited sharp-failure/martingale/label reduction
and NDF/VCF inputs. SAC supplies a direct constructive stopped-law
component within a smaller proper class. It is not an enlargement of
the previously stated position-independent Holder scope.

## SAC1. Exact operational-time realization of the scalar row

Let L_u be the isotropic stable Levy process with generator L_nu,
nu(dw)=|w|^(-d-sigma)dw. Starting at (x0,v0), put

    W_u=v0+L_u,
    A(u)=integral_0^u 1/a(W_s)ds,
    B(u)=x0+eps_tr integral_0^u W_s/a(W_s)ds.

Since lambda<=a<=Lambda, A is continuous and strictly increasing, with

    (u2-u1)/Lambda<=A(u2)-A(u1)<=(u2-u1)/lambda.

Let u(t)=A^(-1)(t), V_t=W_(u(t)), and X_t=B(u(t)). Then X'_t=eps_tr V_t almost
everywhere. A change of variable in the compensated stable martingale
identity shows that V has the exact row a(V_t)nu at physical time t.
This is an actual construction for the original scalar generator. It
requires no derivatives or continuity of a. The deterministic time change
of its martingale integrals also gives the usual stopped identity for
smooth bounded tests with the required bounded generator integrals.

The independence used below belongs ONLY to this fixed operational
stable process L. The physical residual after different marks is not
asserted to be independent or identical.

## SAC2. Statement of the component theorem

Fix compact starting sets |x0|<=X0, |v0|<=V0, a target position ball
B_(X1), a target velocity ball B_(V1), and physical ages 0<T0<T1.
There are an operational horizon H, an integer N=d+2, a finite symmetric
constant-rate mark channel mu<=nu, and a constant c_*>0, depending only
on these displayed parameters and d,sigma,lambda,Lambda, with the
following property.

Let tau_N be the N-th jump of this channel in the operational process,
and stop at physical age

    Theta=A(min(tau_N,H)).

Uniformly over every Borel amplitude a in the displayed range and every
starting point in the compact sets, the ACTUAL stopped receiving law has

    Law(Theta,X_Theta,V_Theta)
       >=c_* 1_((T0,T1) x B_(X1) x B_(V1)) dt dx dv.  (SAC2.1)

The inequality is a domination of finite measures, not merely a support
or concentration assertion. Physical age is genuinely part of the
output. A fixed physical-time endpoint density is not inferred from it.

An exit-stopped version has the same component whenever the explicit
good-path buffer in SAC7 is contained in the equation region.

## SAC3. One finite channel and one actual independent residual

Set n=d+1 and choose an operational first-jump band [u0,2u0], with

    2u0/lambda<=T0/8.

Choose H>2u0+Lambda T1. All later constants can be fixed in the following
order: H; a residual radius r; a large simplex size R; a small nuisance
radius epsilon; and a finite mark radius M containing all marks below.

For example, the n simplex vertices are

    xi_0=-R sum_(i=1)^d e_i,       xi_i=R e_i, 1<=i<=d.

Their mean is zero. Their difference matrix is

    A_xi=[xi_1-xi_0,...,xi_d-xi_0]=R(I+11^T),

whose smallest singular value is R. Choose epsilon<=R/(8 sqrt(d)),
and restrict nuisance plateau offsets b_j to B_epsilon(xi_j), j=0,...,d.
The corresponding difference matrix A_b has smallest singular value
at least R/2, and the mean bar b has norm at most epsilon.

Take mu(dw)=kappa 1_(|w|<=M)dw, with kappa=M^(-d-sigma). Then mu<=nu,
including near zero, and it has finite total mass. Write L=Z+J, where
J is the compound Poisson process with mark measure mu and Z has Levy
measure nu-mu. These two processes are genuinely independent.

The elementary stable upper maximal estimate gives

    P(sup_(u<=H)|Z_u|>r)<=C H r^(-sigma).

It follows by separating marks larger than r and applying the L2
maximal inequality to the compensated smaller marks. It uses no first
tail moment. Choose r so that the good residual event G={sup|Z|<=r}
has probability at least 1/2. This choice is uniform in the later channel
radius M, because nu-mu<=nu is still even.

On the event of exactly N channel jumps before H, write their ordered
times as

    s0 in [u0,2u0], s1,...,s_(d+1),

where the final time s_(d+1) is the stopping jump. Parameterize the first
n marks by the plateau offsets b_0,...,b_d:

    w_1=b_0-v0,       w_(j+1)=b_j-b_(j-1), 1<=j<=d.

Parameterize the final mark by its receiving velocity z:

    w_N=z-Z_(s_(d+1))-b_d,       |z|<V1.

This affine triangular mark change has Jacobian one for each fixed
residual path and the jump times. Choose M after R,epsilon,r,V0,V1 so
that all these marks lie in its ball. Almost surely there is no
simultaneous jump of Z at a channel jump time; the usual predictable
left-limit version gives the same formula on a null-set completion.

Before the first jump the velocity is v0+Z. On plateau j it is b_j+Z.
The final jump changes velocity to z without changing position or the
continuous physical clock. The unconditional joint channel density on
ordered times and marks is

    exp(-mu(R^d)H) kappa^N ds0 ... ds_(d+1) dw_1...dw_N.

Conditioning on Z and G is legitimate because this is the independent
operational split, before the state-dependent physical time change.

## SAC4. The physical-duration map is triangular and uniformly controlled

Fix the good residual path, s0, and all nuisance offsets b_j. Put

    F_j(u)=integral_0^u 1/a(Z_s+b_j)ds,
    E_j(u)=integral_0^u Z_s/a(Z_s+b_j)ds.

Each F_j is strictly increasing and bi-Lipschitz, with slopes between
1/Lambda and 1/lambda almost everywhere. Each E_j is Lipschitz with
constant at most r/lambda. Let s_(j+1) be the right endpoint of plateau
j, and define its PHYSICAL duration

    theta_j=F_j(s_(j+1))-F_j(s_j),       j=0,...,d.

Given positive theta_j, the operational endpoints are uniquely recovered
recursively by

    s_(j+1)=F_j^(-1)(F_j(s_j)+theta_j).               (SAC4.1)

This remains true although later segments depend on all preceding
durations. That dependence is exactly the triangular recursion, not
an independence assertion. Its endpoint Lipschitz bound is finite and
uniform, depending only on d,lambda,Lambda. For instance each step has
Lipschitz constants at most Lambda/lambda in its previous endpoint and
Lambda in its new physical duration.

Repeated one-dimensional absolutely continuous substitutions give

    ds1 ... ds_(d+1) >=lambda^n dtheta_0 ... dtheta_d (SAC4.2)

on every admissible duration set; the upper density bound is Lambda^n.
Equivalently the triangular forward Jacobian is the product of the
positive ENDPOINT derivatives 1/a(Z_(s_(j+1))+b_j). No derivative of a
or Z, and no equality of a at different boundaries, is used. Formula
(SAC4.2) can be justified solely by the successive one-dimensional
substitutions, avoiding a pointwise multivariable differentiability
claim about the Borel amplitude.

The initial physical time and position are

    t_init=integral_0^s0 1/a(v0+Z_s)ds<=T0/8,
    x_init=x0+eps_tr integral_0^s0 (v0+Z_s)/a(v0+Z_s)ds.

For total physical age T, the remaining duration is S=T-t_init. All
operational endpoints produced by positive durations of sum S<=T1
satisfy s_(d+1)<=2u0+Lambda T1<H, so the operational horizon is preserved.

## SAC5. Spatial coverage at every target physical age

Fix T in (T0,T1), so S>=7T0/8. Parameterize durations by y in a small
d-dimensional ball:

    theta_i=S/n+y_i,   1<=i<=d,
    theta_0=S/n-sum_i y_i,
    |y|<=b0 S,        b0=1/(8 n sqrt(d)).

Every duration is positive. The transformation from (T,y) to all n
durations has absolute Jacobian one. At the final stopping jump,

    X=x_init+eps_tr S bar b+eps_tr A_b y+E(y),
    E(y)=eps_tr sum_(j=0)^d [E_j(s_(j+1)(y))-E_j(s_j(y))].  (SAC5.1)

The exact error estimates are

    |E(y)|<=r S,
    Lip_y E<=C_E(d,lambda,Lambda) r.                 (SAC5.2)

The first uses the actual positive physical duration measure. The
second follows from (SAC4.1) and the Lipschitz bound r/lambda on every
E_j. It does not differentiate the residual path or the amplitude.

Choose R large enough that

    2 C_E r/R<=1/2

and, uniformly over all displayed starting and nuisance parameters,

    (2/R)[X1+|x_init|+epsilon S+r S]<=b0 S.          (SAC5.3)

There is no circular parameter choice: |x_init| is bounded by
X0+(V0+r)T0/8, S lies in [7T0/8,T1], and epsilon can first be chosen as
a fixed sufficiently small multiple of R, with its contribution moved
to the right of (SAC5.3). The remaining terms are fixed before increasing
R. Equivalently one may choose a fixed small epsilon independent of R.

For each target x in B_(X1), the map

    y -> (eps_tr A_b)^(-1)[x-x_init-eps_tr S bar b-E(y)]

is a contraction of the closed y ball into itself. Its fixed point is
unique and gives X=x. Thus every target position is covered at every
target physical age. The spatial map in (SAC5.1) has a uniform Lipschitz
constant K<=C_d R+C_E r+2 epsilon sqrt(d). The elementary Lipschitz volume
inequality therefore yields, for every Borel spatial target D subset
B_(X1),

    |{y: X(T,y) in D}|>=K^(-d)|D|.                  (SAC5.4)

The contraction also gives injectivity and a Lipschitz inverse on the
image, although only the displayed lower measure estimate is needed.
All maps are measurable in the residual path and nuisance parameters:
monotone inverses of the F_j are measurable, and the fixed point is the
limit of measurable contraction iterates.

## SAC6. The actual stopped-law prefactor

Combine the ordered Poisson density, the unit mark Jacobian, (SAC4.2),
the unit duration-to-(T,y) Jacobian, and (SAC5.4). Integrate s0 over its
band, each b_j over its nuisance ball, and average the good residual
event of probability at least 1/2. For example a valid positive lower
constant is

    c_*=(1/2) exp(-mu(R^d)H) kappa^N
                u0 |B_epsilon|^n lambda^n K^(-d).   (SAC6.1)

For a general Borel subset of the target (T,x,z) box, use its spatial
sections at fixed T,z and Fubini; final z has the unit mark Jacobian.
This proves (SAC2.1) as a measure inequality. The event of no other
channel jumps through H is used only to exhibit a submeasure of the
stopped law. It does not condition or alter that law after stopping.

The stopping age is an actual physical stopping time under the time
change, since A is adapted, continuous, and strictly increasing. It is
bounded by H/lambda. Thus no unsupported source weighting is introduced
when this component is used in a stopped martingale comparison.

## SAC7. Explicit local buffers and the oscillation consequence

On the good component before stopping, the velocity is bounded by

    V_good=max(V0+r,max_j |xi_j|+epsilon+r,V1),

and the physical age is at most T1. Therefore

    |X_t|<=X0+V_good T1,        0<=t<=Theta.

If this position ball and velocity ball lie strictly inside the actual
source equation patch, stopping additionally at its first exit leaves
the component (SAC2.1) unchanged. The initial physical time must have
at least H/lambda of past available, or the process is also stopped at
the actual past face; the good component needs only the available ages
(T0,T1). No coefficient outside the equation patch is used by these
good paths.

These buffer conditions can be realized locally with structural scale
ratios: first choose the plateau simplex inside a prescribed velocity
buffer; then choose T1 small enough that H^(1/sigma), hence r, is a
sufficiently small fraction of R and that V_good T1 fits the position
buffer. Choose the starting/target position radii to be a sufficiently
small fraction of R T0, the initial jump band sufficiently short, and
T1/T0 fixed greater than one. The conditions in SAC3--5 then hold. A
kinetic rescaling multiplies velocity, physical time and position by
rho, rho^sigma and rho^(1+sigma), respectively. The new amplitude is
again Borel, autonomous in velocity, and between the same lambda,Lambda.

For a bounded classical solution f of the original scalar-amplitude
equation, suppose 0<=f<=1 on all stopping destinations and |h|<=H_f in
the source patch. Use the eps_tr=-1 realization in backward physical
age. Its stopped martingale identity gives

    f(t,x,v)=E f(t-Theta,X_Theta,V_Theta)
                       +E integral_0^Theta h(t-s,X_s,V_s)ds.

For two starting points whose target boxes share the SAME absolute
receiving-time interval, the two stopped laws have common mass at least
eta=c_* times the volume of that common (time,x,v) box. Consequently

    |f(z_0)-f(z_1)|<=1-eta+2 H_f H/lambda.           (SAC7.1)

For starting physical times in a terminal interval of width less than
T1-T0, their target absolute-time intervals have a common positive
length. Thus the shared-time requirement is literal, even when the two
starting times differ. On the remaining stopping mass one uses only
the global bound 0<=f<=1.

This is a genuine buffered oscillation contraction in the autonomous
scalar-amplitude proper class. A complete localized Holder corollary
requires the usual nonlocal exterior normalization or an explicitly
checked coupling/iteration, which is not supplied by this note alone.
It is not asserted for a(t,x,v): then the plateau clock integrands
would depend on the evolving physical position/time, and the fixed
functions F_j used in the triangular proof would no longer exist.

## SAC8. Any fixed even stable-comparable Levy profile

The same proof works for K(v,w)=a(v)j(w), where j is one FIXED even
Levy density with lambda_0 nu<=j<=Lambda_0 nu. Use the fixed Levy process
with generator L_j in SAC1. In SAC3 take the finite constant channel
kappa 1_(|w|<=M)dw with kappa=lambda_0 M^(-d-sigma), and use the
upper maximal estimate with Lambda_0 for its independent residual.
Every clock, mark, duration and geometric step is unchanged. Constants
then depend only on the displayed bounds for a and j and the same
compact/time parameters. No smoothness or radial symmetry of j is used.

The profile must be fixed across physical states and time. Allowing
j=j(t,x,v,w) would remove the single independent operational Levy path
and does not follow from this corollary.
