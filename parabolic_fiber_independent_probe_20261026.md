# Actual-time receiving entropy: a scalar diagnostic and its exact limits

Date: 2026-10-26. Author: `/root/fresh_target_attack/parabolic_fiber`.
Status: auxiliary result; a separate agent found no gap in PFI1--PFI4,
with the shared-discovery dependency disclosed below.
This does not prove the unrestricted kinetic Holder target or the moving-set
hitting estimate needed for it. Its positive statement is periodic in velocity
and spatially homogeneous. It is recorded because it prevents a misleading
upgrade of the scalar-factor snapshot obstruction RET5 into an actual-time
obstruction merely by switching its coefficient in time.

## PFI1. Interior temporal BV for actual scalar-factor solutions

Fix `0<sigma<2`, `0<lambda<=Lambda`, and the velocity torus
`T=R/(2pi Z)`, with unnormalized Lebesgue measure. On smooth periodic functions
put

    L0 g(v) = (1/2) integral_R delta_w^2 g(v) |w|^(-1-sigma) dw,
    A=-L0.

Thus A is nonnegative and self-adjoint on L2(T), with Fourier symbol
`c_sigma |n|^sigma`, where
`c_sigma=2 integral_0^infinity (1-cos r)r^(-1-sigma)dr>0`.
Let f be a bounded classical periodic solution on `(0,T] x T` of

    f_t = a(t,v) L0 f + h(t,v),
    lambda <= a <= Lambda,
    |f|<=M,  |h|<=H.                                      (PFI1.1)

No differentiability of a in either variable is imposed. For definiteness,
classical means enough local-in-time regularity to differentiate
`E(t)=<f(t),A f(t)>` and use self-adjointness; smooth f suffices. The same
calculation applies to energy-regular solutions by approximation whenever
that approximation is separately justified.

For every `0<delta<T`,

    E(delta) <= (2pi/lambda)(M^2/delta+M H),               (PFI1.2)

and

    integral_delta^T ||f_t||_2^2 dt
      <= (2 Lambda^2/lambda) E(delta)
         +4pi(1+Lambda^2/lambda^2) H^2(T-delta).          (PFI1.3)

In particular the bound is independent of the initial velocity energy and
all oscillation frequencies of a and f.

Proof. Since f_t=-a A f+h, self-adjointness gives the exact identity

    E' = -2 integral_T a |Af|^2 +2 integral_T h Af.

Young's inequality gives

    E' <= -lambda ||Af||_2^2 +(2pi/lambda)H^2.           (PFI1.4)

If M=0 the claim is immediate. Otherwise Cauchy--Schwarz yields
`E^2<=2pi M^2 ||Af||_2^2`, and hence

    E' <= -c E^2+B,
    c=lambda/(2pi M^2),  B=2pi H^2/lambda.

For any starting time s>0 the function
`sqrt(B/c)+1/[c(t-s)]` is a supersolution of this scalar differential
inequality on t>s and diverges at s. Comparison bounds E(t) by it,
regardless of the finite value E(s). Letting s decrease to zero proves
PFI1.2. Integration of PFI1.4 then gives

    lambda integral_delta^T ||Af||_2^2
       <= E(delta)+(2pi/lambda)H^2(T-delta).

Finally `||f_t||_2^2<=2Lambda^2||Af||_2^2+2||h||_2^2` proves PFI1.3.
The proof differentiates f and the fixed operator A, never a.

Let `psi in L2(T)` be fixed and let eta be C1 on [-M,M]. The actual receiving
entropy average

    H_eta(t)=integral_T psi(v) eta(f(t,v)) dv

satisfies

    TV_[delta,T](H_eta)
      <= ||psi||_2 sup_[-M,M]|eta'| sqrt(T-delta)
           (integral_delta^T ||f_t||_2^2 dt)^(1/2).      (PFI1.5)

This follows directly from the chain rule and Cauchy--Schwarz. Convexity of
eta is not required for this particular estimate. For a homogeneous-in-x
primitive `F(t,x)=(x-a0)H_eta(t)` over a spatial interval of length L,

    integral_delta^T sup_x |F_t(t,x)|dt
       <= L TV_[delta,T](H_eta).                        (PFI1.6)

This is a genuine actual-PDE bound, in its stated restricted geometry.
Globally bounded whole-line functions need not be in L2, and PFI1 does not
assert the whole-line statement without additional localization estimates.
It also does not establish the small relative variation `V_F<m` required
by SPF2; a finite bound and that strict inequality are different claims.

## PFI2. Why RET5 does not contradict PFI1

RET5 uses scalar-factor kernels `K_n(v,w)=b_n(v)|w|^(-1-sigma)` and smooth
small-amplitude snapshots whose signed receiving collision average diverges.
At a single initial time `||Af||_2` can be arbitrarily large even when the
fixed energy E is small. PFI1 permits that instantaneous behavior, but
controls its actual-time duration. There is an especially sharp statement
when h=0 and the initial energy trace E(0) is finite: the exact identity gives

    integral_0^T ||f_t||_2^2 dt
       <= (Lambda/2)[E(0)-E(T)] <= (Lambda/2)E(0),

and consequently

    TV_[0,T](H_eta)
       <= ||psi||_2 sup|eta'| sqrt[Lambda T E(0)/2].    (PFI2.1)

Thus a periodic version of RET5 with initial stable energy tending to zero
has receiving-entropy total variation tending to zero under any such
scalar-factor, source-free evolution, despite its possibly divergent
initial collision current. This conclusion includes the initial layer.

Thus evolving RET5 snapshots, or allowing arbitrary measurable temporal
switching among scalar factors, does not by itself produce divergent
interior-time receiving BV on the torus with bounded source and solution.
Any such witness would have to use an ingredient excluded from PFI1, such
as genuine jump-labelled dependence, kinetic transport, uncontrolled
boundary input, or a receiving entropy whose derivative grows with n.

## PFI3. The exact kinetic commutator

This paragraph is an exact identity for sufficiently decaying smooth f on
`R_x x R_v`, or for periodic x and decaying v, so all integrations by parts
are legitimate. It is not a periodic-velocity transport assertion: the
coefficient v is not a periodic function of v.

For the scalar-factor kinetic equation

    f_t+v f_x=-a(t,x,v)Af+h,

the same energy, now integrated in x and v, satisfies

    E' = -2 integral a|Af|^2 +2 integral h Af
         + integral ([A,v]f) f_x.                     (PFI3.1)

Indeed, if `I=integral v f_x Af`, self-adjointness and integration by parts
in x give `2I=-integral ([A,v]f)f_x`. For the Fourier convention
`hat f(xi,eta)=integral exp[-i(x xi+v eta)]f(x,v)dx dv`,

    symbol([A,v]) = -i c_sigma sigma eta|eta|^(sigma-2),

and the last term of PFI3.1 is

    -c_sigma sigma integral xi eta|eta|^(sigma-2)
                                  |hat f(xi,eta)|^2 dxi deta,             (PFI3.2)

up to the fixed Plancherel normalization. The commutator pairing can be
interpreted distributionally; its Fourier expression is locally integrable
at eta=0 for sigma>0. No general L2 claim for `[A,v]f` is needed. Away from
eta=0 this expression
has both signs. Smooth real Fourier packets supported near `(xi,eta)=
(N,-1)` and its negative have a positive commutator term of order N,
while `||Af||_2^2`, E and `||f||_2^2` remain of order one. Consequently this
term is not controlled by a universal multiple of those velocity-only
quantities. This is an obstruction to this particular energy estimate,
not to kinetic hypoelliptic estimates involving additional x information.

## PFI4. A fixed jump-labelled kernel can reverse this energy's sign

Even without transport, the fixed-A dissipation in PFI1 is not an algebraic
consequence of increment evenness at arbitrary contrast. Here is a smooth
periodic example, at one fixed ellipticity tuple depending only on sigma
and the choices made below.

Choose

    1/4 < epsilon < 2^(-sigma),
    g(v)=cos v-epsilon cos(2v).

This interval is nonempty because sigma<2. At v=0,

    Ag(0)=c_sigma(1-epsilon 2^sigma)>0,
    delta_w^2 g(0)=(-1+4epsilon)w^2+O(w^4)>0

for sufficiently small nonzero w. By continuity there is a compact patch
with v near zero and w in an annulus away from zero where both quantities
are strictly positive. Choose a nonzero smooth function `0<=q<=1`, periodic
in v, even in w, and supported in that patch and its reflected w patch.
Then

    Q=(1/2) integral_T integral_R
                   (Ag)(v) delta_w^2g(v) q(v,w)|w|^(-1-sigma)dw dv >0.

For the even stable coefficient

    k(v,w)=lambda+(Lambda-lambda)q(v,w),
    L_k g=(1/2)integral delta_w^2g(v) k(v,w)|w|^(-1-sigma)dw,

one has exactly

    <Ag,L_k g> = -lambda ||Ag||_2^2 +(Lambda-lambda)Q.  (PFI4.1)

Choose any finite `Lambda>lambda[1+||Ag||_2^2/Q]`. Then this pairing is
strictly positive. Thus the formal derivative `2<Af,L_k f>` of the
fixed energy is positive at f=g. All coefficients are smooth, even in the
increment, and satisfy one fixed positive lower and finite upper bound.
No pair symmetry is claimed.

If an actual classical bounded-source realization of this instantaneous
calculation is desired, take `f(t,v)=g(v)+t L_k g(v)` for `|t|<=tau` and
`h(t,v)=-t L_k^2 g(v)`. Then f_t=L_k f+h exactly, f and h are smooth and
bounded on this fixed compact cylinder, h(0)=0, and E'(0)>0. This does not
give a divergent integrated BV example or refute an alternative energy.

## Scope of the resulting obstruction map

The scalar homogeneous actual-PDE estimate is positive and uniform on
interior time intervals. Its two failed extensions are explicit: kinetic
transport creates the uncontrolled commutator PFI3, while genuinely
jump-labelled coefficients destroy the fixed-A dissipation by PFI4. No
actual-time divergence of the smooth receiving primitive is established
for the full class, and the signed current in SPF3 remains unbounded by
the presently available full-class estimates.

## Verification and dependence

The separate agent `/root/fresh_target_attack/parabolic_fiber/actual_time_variation`
reported scoped NO_GAP_FOUND for PFI1--PFI4 after reconstructing the source
constants and singular supersolution in PFI1, the sign and Fourier witness
in PFI3, and the positive patch and actual realization in PFI4. That agent
supplied the initial scalar-energy observation, so its check of PFI1 is a
separate reconstruction of a shared-discovery result, not independent
discovery. A follow-up check also returned NO_GAP_FOUND for the exact
source-free PFI2.1 bound and the distributional clarification in PFI3.
