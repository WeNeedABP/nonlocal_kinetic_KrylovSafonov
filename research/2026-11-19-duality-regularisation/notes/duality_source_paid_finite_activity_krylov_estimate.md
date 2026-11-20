# Source-paid finite activity gives a quantitative kinetic occupation estimate

Date: 2026-11-19. Author: `/root/adjoint_duality`.

Status: auxiliary actual-law theorem candidate; independent audit
requested. The estimates are linear in EXPECTED activity on the same
history. They do not give a terminal density bound or a lower overlap
for unrestricted rough rows.

## 1. Exact actual-law hypothesis

Let Z_t=(X_t,V_t), 0<=t<=H, be one conservative kinetic law with
X'=V, no continuous velocity martingale, and the original even
symmetric-truncation convention. Its predictable velocity mark row
is q(t,omega,w), bounded above and below by fixed positive constants.
The row may depend on the whole past. Fix a constant isotropic
reference coefficient u>0 and suppose

    A_H=E int_0^H int |q(t,omega,w)-u|nu(dw)dt<infinity,
    nu(dw)=|w|^(-d-sigma)dw, 0<sigma<2.                (K1)

For a finite initial population of mass M, expectations below are
integrals against that population, so K1 is not normalized by a
small cohort mass. No velocity moment is assumed. Write mu_t for
its actual phase marginal.

Define a signed phase-time measure xi by its bounded test integrals:

    int phi(t,z)xi(dt,dz)
       =E int_0^H int [q-u]
                    [phi(t,Z_(t-)+(0,w))-phi(t,Z_(t-))]nu(dw)dt.
                                                               (K2)

It is an honest finite signed measure, not a distributional second
derivative disguised as a measure. Indeed

    ||xi||_TV<=2 A_H.                                (K3)

Evenness makes the small-mark compensating first derivative vanish;
its difference is absolutely integrable because K1 holds. No moment
of the outer receiving marks is used. The complete original sending
and receiving terms occur in K2.

## 2. Same-history Duhamel identity

Let S_t be the constant-u kinetic stable semigroup and
Theta_t(x,v)=(x+tv,v). Its centered density p_t gives

    S_t^*delta_z(dz')=p_t(z'-Theta_t z)dz'.

The exact actual marginal equation is

    mu_t=S_t^*mu_0+int_[0,t] S_(t-s)^*xi(ds),          (K4)

with the usual absence of a positive-time atom of xi in this actual
row case. One direct proof tests the actual martingale identity
against S_(t-s)phi and cancels the constant generator. First use a
positive final-time buffer and bounded smooth tests, and then remove
the buffer by stochastic continuity and K3. The free-transport
shift is kept inside the test, so this proof does not ask for E|V|.
Finite mark annuli and localization give the same identity; K1 is
the absolute domination for their difference term.

Equivalently K4 is the unique finite-measure mild solution of the
constant kinetic equation with the ACTUAL signed source K2. No
coefficient is moved to a receiver or replaced by an independently
chosen future row.

## 3. The constant kinetic kernel bounds needed here

Set

    Q=d+2d/sigma,             p_*=1+1/Q.

The fixed isotropic reference satisfies

    ||p_t||_1=1, ||p_t||_infinity<=C t^(-Q),
    ||D_x p_t||_1<=C t^(-1-1/sigma),
    ||D_v p_t||_1<=C t^(-1/sigma).                    (K5)

These facts have a short self-contained proof already reconstructed
in FDM, `finite_rate_kinetic_duhamel_modulus_20261027a.md`, blob
`b06744e5986987ff357ace4336dd3eba2ce296b6`, which I read completely.
Represent the isotropic stable noise as Brownian motion subordinated
by an independent sigma/2-stable increasing process. Conditional on
that process the kinetic vector is Gaussian. Two separated time
intervals give a covariance lower bound by a constant times the
smaller of their subordinator increments. All negative moments of
those increments are finite, by their Laplace transform and the
Gamma integral. Conditional Gaussian density and derivative bounds
therefore prove finite infinity and first-derivative L1 norms at
time one. Scaling by `(x,v)=(t^(1+1/sigma)x_1,t^(1/sigma)v_1)`
proves K5. These bounds are also included in Hou--Zhang, Theorem
1.1(ii), <https://arxiv.org/html/2410.18614v2>; only its constant
isotropic case is used.

## 4. Weak endpoint density and a Krylov inequality

The actual phase-time occupation has a density rho(t,z) on
(0,H) times R^(2d). Moreover, for every measurable set E of finite
space-time Lebesgue measure,

    int_E rho(t,z)dt dz
                    <=C (M+2 A_H)|E|^(1/(Q+1)).      (K6)

This is the weak L^(p_*) bound with a completely explicit activity
carrier. To prove it, put G(t,z)=1_(0<t<H)p_t(z). By K5,

    |{G>lambda}|
       <=lambda^(-1) min(H,(C/lambda)^(1/Q))
       <=C lambda^(-p_*).

Integrating `min(|E|,C lambda^(-p_*))` in lambda yields
`int_E G<=C |E|^(1-1/p_*)`. Each kernel in K4 is a space-time
translate with the kinetic shear `z->z-Theta_(t-s)z_s`; this
change of variables has Jacobian one. Hence the same set integral
bound holds for each source point. Dominate the signed source by
its variation, integrate the nonnegative kernels, and use K3.
This simultaneously proves absolute continuity and K6.

For every 1<=p<p_*, Minkowski and the elementary estimate
`int p_t^p<=||p_t||_infinity^(p-1)` also give

    ||rho||_(L^p((0,H) times phase))
       <=C_p (M+2 A_H) H^([1-Q(p-1)]/p).            (K7)

In dual form, for r>Q+1 and every nonnegative f in L^r,

    E int_0^H f(t,Z_t)dt
       <=C_r (M+2 A_H) H^(1-(Q+1)/r)||f||_r.         (K8)

For indicator tests K6 is the endpoint statement. The endpoint
strong L^(p_*) norm is not asserted. The initial point mass is
allowed: its constant-reference kinetic potential has exactly the
same integrable subcritical power used in the proof.

## 5. Phase translation moduli of actual occupation

The density also satisfies, for each spatial translation a,

    int_0^H ||rho(t,x+a,v)-rho(t,x,v)||_(L1_xv)dt
       <=C (M+2 A_H) min(H,|a|^(sigma/(1+sigma))).    (K9)

Indeed K5 gives the reference TV bound
`C min(1,|a|t^(-1-1/sigma))`. Its integral over an age interval
of length at most H is at most the right-hand modulus. Apply K4
and Tonelli to the actual finite variation source. The source time
s retains age t-s throughout; no age is substituted for s.

For a pure output velocity translation b the same reasoning gives

    int_0^H ||rho(t,x,v+b)-rho(t,x,v)||_1 dt
                         <=C (M+2 A_H) Omega_sigma(|b|,H), (K10)

where

    Omega_sigma(a,H)=
      min(H,a^sigma),                         sigma<1;
      min(H,a[1+log_+(H/a)]),                 sigma=1;
      min(H,a H^(1-1/sigma)),                 sigma>1.

The constants absorb the harmless factors in the three elementary
age integrations. In particular, when sigma>1 the same integral
argument gives the distributional velocity BV estimate

    int_0^H ||D_v rho(t,.)||_TV dt
                         <=C(M+2 A_H)H^(1-1/sigma). (K11)

K9--K11 concern the ACTUAL occupation density. They are not transition
TV moduli in the initial phase, and they do not imply a common
component between two macroscopically separated initial states.

## 6. Source payment for the new one-sided row

Now use the row in
`root_one_sided_semiconcave_selector.md`, blob
`dc05113153b9880f6b186273d927c896046d660e`. Write Delta=u-ell,
D=delta^2_(J_c w)F. In addition to its square-action estimate, the
selector has the pointwise L1 estimate

    0<=u-q=Delta D_+/sqrt(D_+^2+e^2 F^2)
                                      <=Delta D_+/(eF).

Therefore its expected ACTUAL finite activity obeys

    A_H<= (Delta/c_R) E int_0^H R/(eF)dt,            (K12)

where R is the SAME reserve satisfying
`R>=c_R int |D|nu`. On a fixed preterminal interval [0,H], the
audited logarithmic same-row source passage yields

    A_H<=Delta/(c_R e_min) [
          log F(0,z_0)-E log F(H,Z_H)+int_0^H a].    (K13)

For an exact own birth in the focusing construction, H<T,

    A_H<=Delta/(c_R e_min)[
            beta log(T/(T-H))+int_0^H(a0+ae)].        (K14)

For mass M, the bracket is multiplied by M when the same deterministic
bound applies to all its initial points. A tagged or conditional
population uses its actual initial heights and total mass; one must
not divide an unconditional action estimate by an unrecorded rare
event probability.

Combining K14 with K6--K11 produces regularization estimates with
constants LINEAR in this source-paid activity. They do not contain
the exponential of the deterministic dominating proposal count.
For example at H=theta T, 0<theta<1, the explicit dependence is

    1+C_(theta,k)[(beta+A0)/e0+D1 e0^(-sigma/2)],
    D1=(beta Q0/(ST))^(sigma/2),                      (K15)

up to the fixed ellipticity factors. The source/regularization
parameter tradeoff in K15 remains and is not declared closed.

There is no circular proof of the source passage here. At a fixed
preterminal stage OS already supplies a deterministic finite activity
envelope, so K1 holds and the actual law exists. The audited source
passage then improves the quantitative activity constant from that
deterministic envelope to K13--K14. One can also use K4--K6 as an
independent proof of occupation absolute continuity before making
that improvement.

## 7. Exact scope and antecedents

FDM already proves polynomial quantitative regularity for finite
UNIFORM perturbation rates. Its gradient proof and finite-rate
Duhamel principle are antecedents, not new claims here. The present
estimate places the signed source on the actual forward measure,
uses its EXPECTED total activity rather than the supremum rate,
and pays that activity by the newly established same-row source.

I also read the complete DPF26 note
`native_product_forcing_kinetic_duhamel_projection_gain.md`, blob
`1edf8332b697796585f76f4aadda2016e786e186`, and SDO32
`native_selector_square_dini_occupation_below_one.md`, blob
`a6e8f84df18c4b41aa385385eea1dafe047f0f32`. DPF's stronger product
forcing gain does not apply to the arbitrary actual source K2.
SDO uses a different critical-square occupation entropy theorem
and had a restricted-order selector premise. K1 here is an actual
finite L1 perturbation premise; it is not inferred from the weaker
critical-square condition.

An independently proved finite signed birth/killing source can be
added to K4, at the cost of its literal total variation in every
display. A killed law must use its TRUE receiving exit measure;
the stopped process held at an artificial point is not silently
substituted for it. No such extra source is needed for K12--K15.

The estimates hold through each fixed preterminal horizon. They do
not give a uniform terminal trace when A_H diverges as H increases
to the focus. Nor do they apply to every rough row merely from
ellipticity: such a row can have infinite L1 distance from u at the
small marks. The original target and the colour-retention versus
communication comparison remain open.
