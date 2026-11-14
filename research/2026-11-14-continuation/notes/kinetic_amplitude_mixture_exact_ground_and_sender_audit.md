# Kinetic amplitude mixing retains a ground reaction

Date: 2026-11-14 UTC. Author: /root/repo_setup.
Abbreviation: **KAM**, version 1.
Status: exact candidate audit and positive source/fine construction;
no closing current estimate. This records why a full kinetic amplitude
mixture does not automatically remove IRA's remaining ground term.

## 1. A well-defined joint reference mixture

Let (Y_b,Z_b) have the unit-time constant-b kinetic stable law

    E exp[i(xi.Y_b+eta.Z_b)]
        =exp[-b int_0^1 psi(r xi+eta)dr].                (KAM1)

Here psi is the original isotropic stable exponent of order sigma.
This is MSO's reference pair after factoring out the kinetic horizon:
an amplitude-kappa future of length tau has the law
(tau Y_(kappa tau),Z_(kappa tau)). Both marginals in KAM1 are exact
stable laws, with scales comparable to b^(1/sigma), and the joint law
scales by b^(1/sigma) in both coordinates. Its density p_b^kin is
smooth: the exponent is comparable to |(xi,eta)|^sigma by continuity
on the unit sphere and positivity away from zero, so its Fourier
transform and all polynomially weighted Fourier transforms are
integrable.

Set

    H_a(y,z)=int_a^infinity p_b^kin(y,z)db/b.

Stable scaling gives the exact distributional identities

    partial_a H_a=-p_a^kin/a,
    div_y(y H_a)+div_z(z H_a)=sigma p_a^kin.             (KAM2)

The total mass of H_a is infinite. Its z marginal is precisely
IRA's one-velocity kernel K_a, because Z_b has density p_b.

Take a fixed positive integrable terminal weight k with IRA's or a
Student ground's bounded relative derivatives. Retain the ORIGINAL
sender ground g(V), and define the sole observation

    F=X+tau(V+Y)+epsilon Z_Gauss,       W=V+Z,
    E_N Phi=zeta^(-1) E_(M_t,Z_Gauss) int H_a(y,z)
        g(V) k(V+z) h(F) Phi(F,I)dy dz,
    zeta=log(tau_*/tau),       a=A tau,                 (KAM3)

with one fixed structural A>=1 and fixed positive Gaussian floor.
Only the displayed spatial output is observed. The original physical
population and label are unchanged.

The velocity marginal gives, uniformly in v and for a<=1,

    int_a^infinity E k(v+Z_b)db/b <= C[1+log(1/a)].      (KAM4)

Indeed use bounded k below age one and the stable bound
P_b k<=C b^(-d/sigma)||k||_1 above age one. Thus KAM3 is finite,
and its integrated reference weight is at most C g(V) on the fixed
horizon interval. Original same-decoder fidelity transfers.

There is also a uniform positive weighted spatial-reference moment.
For any 0<p<sigma d/(d+sigma), choose theta with
p/d<theta<1-p/sigma. Holder's inequality and the two marginal bounds
give, for b>=1,

    E[k(v+Z_b)|Y_b|^p]
      <=C (E k(v+Z_b))^theta
                  (E|Y_b|^(p/(1-theta)))^(1-theta)
      <=C b^((p-theta d)/sigma).

For b<=1 use bounded k and the ordinary stable p moment. Consequently

    int_a^infinity E[k(v+Z_b)|Y_b|^p]db/b<=C,            (KAM5)

uniformly in v and 0<a<=1. The same bound for a>1 follows by
deleting a positive portion of the integral. Together with
sup_v g(v)|v|^p<infinity, KAM4 proves an O(tau^p) weighted displacement
bound after normalization. The original spatial classifier therefore
has the same constant fine budget as MSO/IRA. The genuine source floor
also persists: restrict b to a fixed compact interval above AH and
the joint reference variables to a compact event, then use the actual
product birth's positive velocity density exactly as in MSO17.

## 2. Exact reverse current: the reaction has changed its vector, not vanished

Let u be KAM3's own posterior and R its squared Bayes risk. The full
original physical current J acts with the reference pair (y,z) held
fixed. An original mark w translates F by tau w and W by w, and acts
also on the retained sender ground g(V). Write L_a for the same
posterior's unnormalized lower face with p_a^kin replacing H_a, and
S for the actual original birth loss.

Explicit reverse time and the original transport leave

    zeta^(-1) E int H_a g(V)k(V+z)
                     y.grad_F[h(F)|I-u(F)|^2]dy dz.

Use KAM2 and integration by parts in BOTH reference coordinates.
The y derivative of the final test is tau times its F derivative;
its z derivative acts only on k(V+z). Therefore the exact result is

    R'=J-S+R/(tau zeta)
          -(sigma+1)L_a/(tau zeta)-D_k^joint/tau,

    D_k^joint=E_N[Z.grad log k(V+Z)|I-u(F)|^2].           (KAM6)

This calculation can be made with finite reference and output cutoffs.
It does not require an unproved first moment of Y: the outer cutoff
terms are bounded by the finite H_a k mass, and the surviving signed
ground derivative is absolutely integrable through the z marginal:

    int H_a(y,z)|z||grad k(v+z)|dy dz
       =int K_a(z)|z||grad k(v+z)|dz<=C.                (KAM7)

The last inequality is exactly IRA16 for an integrable k with
integrable gradient and bounded gradient. Finite Gaussian output
derivatives and the complete finite large-mark intensity give the
fixed-floor physical cutoff legality as in MSO/IRA. The full original
receivers are retained throughout.

Thus putting the terminal weight inside an actual kinetic reference
future avoids a *separate* commutator at one fixed amplitude, as MSO
proved, but integration over an infinite amplitude range and extraction
of its lower face lead to the explicit reaction KAM6. The sign of this
reaction is not favorable in general. Moreover RKP's one-velocity
kernel theorem cannot simply be applied to the joint kernel: the exact
physical shift now acts diagonally on (y,z), while KAM2 uses the sum
of both reference dilations. A new joint current estimate would be
required. Neither issue is resolved by the source/fine bounds above.

## 3. Deleting the sender ground loses the existing native comparison

One might instead retain only the coevolving terminal factor g(W), as
in the fixed-amplitude MSO construction. Infinite amplitude mixing then
has current-phase marginal

    V_a(v)=int_a^infinity P_b g(v)db/b.                 (KAM8)

For fixed a and |v|=R large, restrict b to [R^sigma,2R^sigma] and
the receiving velocity to any fixed compact ball. The stable lower
bound gives p_b(w-v)>=c R^(-d), while g has positive mass on that
ball. Hence

    V_a(v)>=c R^(-d),
    V_a(v)/g(v)>=c R^sigma ->infinity.                 (KAM9)

Normalization by zeta, which is fixed when this pointwise sender
comparison is tested, does not repair it. Therefore MSO13's bounded
amplitude domination by the original Student sender weight does not
extend to this infinite mixture. A new native fidelity comparison is
needed if the sender factor is deleted. KAM3 deliberately retains it
and then has the actual current KAM6, including that factor's action.

KAM6 and KAM9 are exact construction-level obligations, not a
counterexample to the native target or to a possible signed native
prefix estimate. The useful positive facts retained are the finite
observation, genuine source floor, and original-decoder fine budget.
No assertion that this reference future is the actual native future
has been made.

Exact dependencies:

- MSO v1, `c7ed0808b0f05f3187ccd2900dc006113aba70d4`.
- SVS v1, `9dce9829c633bccbe2fe62fb62fa0976eafd9fa4`.
- IRA v1, `7efbe8391d8029c7603886bca2c22c2c7f0bf4b5`.
- RKP v1, `d2e192bdf1acc218c770f314434f07260a7b53a8`, only to
  distinguish its one-velocity kernel hypothesis from the new joint one.
