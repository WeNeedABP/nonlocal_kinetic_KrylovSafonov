# The kinetic critical semigroup: exact flow and a pointwise residual obstruction

Date: 2026-11-15 UTC. Author: /root/lag_flux.
Abbreviation: **KSR**, version 1.
Status: positive semigroup extension and exact actual-law identity; proved
Cauchy calibration obstructing the proposed pointwise H-payment at sufficiently
large ellipticity contrast. This is not a PDE counterexample.

The new ingredient is KCO's positive random-time factorization, version 2,
7ea22b4fa7b4aa2a0b4716b7de911d9b9b84816e. Existing phase-copy mechanisms were
checked before this probe: ASC, 3507c1c689110942907dffb21754f356616a8fe1,
and DCA, e84ea6dec7d61ccef9a2b2b6c5cadbf5b229b646, together with DCA's
written receiving-trace audit. Their deterministic-age signed current is
not claimed as new.

## 1. KCO extends to every conservative semigroup

Let (P_t) be any conservative Markov semigroup, with generator B. Define
positive, possibly infinite, kernel operators

    K_a=int_a^infinity P_t dt/t,
    H_a=int_a^infinity P_t dt/t^2.

Let S_(a,b), 0<a<b, have the probability law constructed in KCO: drift
b-a plus the finite compound-Poisson subordinator with total jump intensity
log(b/a), whose Laplace transform is

    E exp(-x S_(a,b))=E_1(bx)/E_1(ax),      x>0.

Define the genuine Markov operator

    Q_(a,b)=E P_(S_(a,b)).

Then the exact positive identities are

    K_a Q_(a,b)=Q_(a,b) K_a=K_b.                     (KSR1)

No spectral theorem, self-adjointness, spatial translation invariance,
or commutation of transport with velocity diffusion is required.
For a direct proof, the positive locally finite age measure
1_(t>=a)dt/t has Laplace transform E_1(ax). Its convolution with the
law of S_(a,b) therefore has Laplace transform E_1(bx); uniqueness for
positive locally finite measures with finite positive Laplace transforms
identifies it with 1_(t>=b)dt/t. Positive Fubini and the semigroup law
give KSR1, including extended nonnegative values.

The same scalar measure identity gives the conservative age generator

    A_a=B+(R_a-Id)/a,
    R_a=int rho(ds)int_0^infinity exp(-r)P_(ar/s)dr,   (KSR2)
    R_a K_a=K_a-a H_a.

Here rho is KCO's probability measure. On legal tests,

    B K_a=-P_a/a+H_a,
    partial_a K_a=A_a K_a=-P_a/a.                    (KSR3)

Thus the probability mechanism survives for a kinetic semigroup even
though its phase kernel is not an ordinary convolution in the sender.

## 2. The genuine kinetic kernel and actual-law current

Take the reference generator

    B_A=T+A L_0,            T=v.grad_x,

with the constant isotropic stable L_0 and A>0. Let P_t^A be its
conservative kinetic semigroup. Its transition density has the form

    P_t^A((x,v),(x',v'))
       =g_t^A(x'-x-t v, v'-v).                       (KSR4)

The input flight t v is part of the kernel. In K_a^A, the reference
age t is hidden and integrated all the way to infinity. One cannot
replace K_a^A by the translate of the critical density starting from
zero: that would change the actual observation.

Let the original parent population M_s evolve under the full
increment-even row B_q=T+L_q, with literal birth measure B_s.
Use physical time s=T_horizon-tau, the reference lower age a=tau,
and the full phase endpoint o as observed coordinate. A fixed positive
integrable terminal weight chi(o) may be inserted to make the
observation finite. Its actual posterior u(o) is computed under

    dN=M_(T_horizon-tau)(dz,dI) K_tau^A(z,do) chi(o).

Write R for its Brier risk and S for its literal birth loss. The
same-prior envelope rule and KSR3 give

    R'=-S
       +E_M int chi(o)(I-u(o))^2
         [-H_tau^A+(A L_0-L_q)K_tau^A](z,do).        (KSR5)

The generator in the last expression acts in the INPUT velocity z
at its original sender, with q frozen there. No derivative or shifted
receiving value of q appears. Every original mark remains present.

At positive reference floors these formulas can be read first for
bounded compact output tests. Fourier smoothing gives bounded first
two input-velocity derivatives of K_tau and a finite full large-mark
action. The generator identity in KSR3 also gives the bounded action
of T on this critical kernel after the age integration. These facts
justify the complete even-row current and its finite-measure
perspective chain rule in the usual stopped/native order. They do not
supply an upper estimate for its residual.

The natural proposed analogue of RKP would be a pointwise bound

    (A L_0-L_q)K_tau^A
             <=theta H_tau^A+C K_tau^A,   theta<1,  (KSR6)

uniformly over positive floors, all senders/receivers, and all original
rows between lambda and Lambda. Its purpose would be to retain the
negative fraction (1-theta)H in KSR5. The next sections show that no
choice of A can give KSR6 at general contrast.

## 3. Exact Cauchy phase density on the needed slice

Set d=sigma=1 and normalize L_0 to have Fourier symbol -|eta|, so
its velocity Levy measure is dw/(pi w^2). The ratio Lambda/lambda
is unchanged by this harmless common normalization.

For the reference starting from zero at unit time, let g=g_1^1.
Its characteristic function is

    ghat(xi,eta)=exp[-int_0^1 |eta+r xi|dr].

This is integrable. Indeed the displayed integral is a positive
homogeneous norm equivalent to |xi|+|eta|. Hence ordinary Fourier
inversion gives a smooth probability density.

At the velocity slice eta_output=0, change Fourier variables
eta=k xi and use the two equal signs of xi. Writing h=k+1/2,
the time integral divided by |xi| is

    q(h)=h^2+1/4,   |h|<=1/2,
    q(h)=|h|,      |h|>=1/2.

The Jacobian is |xi|. Integration of xi first is absolutely justified
by int q(h)^(-2)dh<infinity. Using
int_0^infinity r exp(-q r)cos(xr)dr=(q^2-x^2)/(q^2+x^2)^2
then gives the exact real formula

    g(x,0)=(1/(2pi^2))[
       1/(x^2+1/4)
       +2 int_0^(1/2)
           ((h^2+1/4)^2-x^2)
                    /((h^2+1/4)^2+x^2)^2 dh].       (KSR7)

The first term is the explicit contribution of |h|>=1/2.
Because h^2+1/4 remains in [1/4,1/2], Taylor expansion in x^(-2)
has a uniform remainder. The x^(-2) terms cancel. The x^(-4)
coefficient inside the brackets is

    -1/4+6 int_0^(1/2)(h^2+1/4)^2 dh
        =-1/4+6(7/120)=1/10.

Consequently

    g(x,0)=1/(20pi^2 x^4)+O(|x|^-6),
                                      |x|->infinity. (KSR8)

This exact Fourier derivation includes the whole Cauchy law.
The same coefficient can be understood from two jumps of opposite
sign: the one-jump phase Levy density has support
0<y/v<1 and equals 1/(pi|v|^3) there, while the horizontal slice
lies outside that cone. No finite-activity approximation is being
used to justify KSR8.

## 4. Two incompatible exact local ratios

For the original reference amplitude A, kinetic scaling gives

    P_b^A((0,v),(0,v))
       =A^(-2)b^(-3)g(-v/(A b),0).                  (KSR9)

First take v=0. The right side is c_A b^(-3), with c_A>0.
Since the input transport vanishes at that sender, KSR3 yields

    A L_0 K_tau^A((0,0),(0,0))=-3 H_tau^A((0,0),(0,0)),
    K_tau^A/H_tau^A=4tau/3.                         (KSR10)

This ratio is exact, not only asymptotic.

Now fix v!=0. Formula KSR8 gives

    P_b^A((0,v),(0,v))
       =[A^2/(20pi^2 v^4)]b+O_(A,v)(b^3),
                                                    b->0. (KSR11)

At infinity its value is O_(A,v)(b^-3), by KSR9 and boundedness of g.
Thus K_tau at this sender/receiver converges to a finite positive
limit as tau decreases to zero, whereas

    H_tau^A((0,v),(0,v))
       =[A^2/(20pi^2 v^4)]log(1/tau)+O_(A,v)(1).     (KSR12)

For completeness the input velocity generator on this slice can
be related to H without differentiating the tail asymptotic.
Let p_b denote the scalar quantity in KSR9, and differentiate the
full transition density in its input x before restricting to this
slice. Scaling gives exactly

    partial_b p_b=-3p_b/b-T_input P_b^A.

The backward semigroup equation is
partial_b P_b^A=T_input P_b^A+A L_0^input P_b^A.
Combining these equations gives

    A L_0^input P_b^A=2 partial_b p_b+3p_b/b.

Integrating against db/b, with the vanishing upper boundary, proves
the exact identity at every tau>0 and every v,

    A L_0 K_tau^A((0,v),(0,v))
          =5 H_tau^A((0,v),(0,v))
                            -2 P_tau^A((0,v),(0,v))/tau. (KSR13)

Even full-small/full-large generator Fubini is legal here:
at a fixed positive floor the transition kernel and its first two
input-velocity derivatives have integrable large-age suprema;
the usual paired small marks and the finite large rate suffice.
No absolute first moment is invoked.

It follows from KSR11--13 that, at each fixed v!=0,

    A L_0 K_tau^A/H_tau^A ->5,
    K_tau^A/H_tau^A ->0,                 tau->0.     (KSR14)

The input flight in KSR4 is essential to the coefficient 5.
Treating the kernel as a translation of g would not give KSR13.

## 5. The proposed H-payment fails at fixed ellipticity contrast

For a constant scalar row q, the residual in KSR6 is simply
(A-q)L_0 K_tau^A. A bound valid for every lambda<=q<=Lambda
must therefore satisfy, by KSR10 with q=Lambda,

    3(Lambda/A-1)<=theta.

At the nonzero-velocity diagonal, KSR14 with q=lambda also forces

    5(1-lambda/A)<=theta.

The C K terms disappear in both limits. Thus a necessary condition is

    3 Lambda/(3+theta) <= A <= 5 lambda/(5-theta).    (KSR15)

For any theta<1 this is impossible whenever

    Lambda/lambda >=5/3.                            (KSR16)

The same two tests can be built into one measurable increment-even
row, taking q=Lambda near input v=0 and q=lambda near one fixed
nonzero input velocity. No spatial or temporal irregularity is
needed for the obstruction.

This conclusion is stronger than a failure of large A alone:
at these fixed admissible d,sigma and contrast there is no A>0
giving the proposed strict H-payment, for any finite C.
Taking A large makes the nonzero-velocity residual approach 5H,
so diffusion acceleration specifically moves that test in the
wrong direction.

The obstruction concerns the universal positive-kernel estimate
KSR6. It does not rule out a native signed estimate using its
actual posterior, a different kernel, an additional favorable
current, or a modified schedule with a genuine extra lower-age
face. It is not a counterexample to the exact PDE target.

For example, replacing the lower age by a=c tau changes KSR5's
kernel expression to

    -H_a+(A L_0-L_q)K_a-(c-1)P_a/a.

That additional face is real. The present pair of calibrations
does not rule out all such two-parameter estimates; it must not
be silently appended to the fixed-a=tau calculation.

## 6. Relation to ASC/DCA and the fine interface

ASC/DCA's reflected copy is a translated noise kernel C_b, not the
full transition P_b in KSR4. Its exact identity is

    partial_b C_b=[T,C_b]+A C_b L_0.

Critical age integration consequently gives a common output transport
and an integrated version of the DCA coefficient current. That is
a valid separate formulation. But C_b is not an ordinary semigroup
under phase addition, so KSR1 cannot simply be asserted for it.
The full P_b semigroup was retained throughout KSR1--16.

Conversely, a coevolving terminal for the full P_b kernel would give
a genuine common OUTPUT-phase Doob transition. Such a changed
experiment must pass its own fine test. The generic compact-color
minorization argument of COF applies whenever the corresponding
normalizer and terminal subsolution hypotheses hold; a c/log fine
floor cannot be dismissed by importing the velocity-bridge moment
from KCO. No native fine theorem for the full-phase family is
claimed in this note.

## Next concrete mathematical obligation

The positive conservative critical-age flow is valid on the full
kinetic semigroup, and KSR5 is its correct actual-law current.
The proposed universal residual payment by a strict fraction of H
fails by the exact fixed-contrast calibration above. A useful next
test must change a real premise: for example retain a separately
accelerated lower face, or estimate an explicitly native signed
combination. Repeating KSR6 with a larger diffusion coefficient
cannot close this route.

