# The exact mass debt when lifting the nonlinear entropy threshold current

Date: 2026-11-02. Author: /root/signed_current.
Status: exact positive-observation algebra and a specific remaining
compactness obligation. The FPE physical boundary is paid. A uniform
Minty-current mass bound is not proved.

## EMD1. Smooth the genuine physical current before lifting it

Fix h and let B(t,omega)=psi(a_h(t,X_t)) at ordinary times, with its
regulated temporal version where needed. FPE gives the true physical
threshold current for this nonnegative posterior-entropy weight,
with finite signed phase remainder Q_h and its cumulative boundary.

Convolve that ENTIRE current and boundary in physical x by the same
Gaussian. Spatial convolution commutes with the kinetic transport
because its coefficient is v. Denote the old observed density by
rho(t,x), and use the ONE old posterior given X+epsilon N=x. Its
joint labels are (V,B). The observed horizontal threshold current is

       H_e(t,x,c)=rho(E[B1_(V<c)], E[BV1_(V<c)]).   (EMD1)

The vertical component is the convolution of the actual nonnegative
quantity B L eta_c(V) against the old phase law. Its mass is uniformly
finite at fixed h by FPE's hinge payment. Its boundary is the spatial
convolution of Q_h(v<c)dc, also uniformly finite in total variation
on compact threshold strips. These are genuine observed currents,
not an invented common conditional kernel for old and tagged laws.

Let U_e be the physical Gaussian convolution of
U(t,x)=E(x-X_t)_+. Its smooth Hessian is

 D2 U_e=rho [[E V^2,-E V],[-E V,1]].               (EMD2)

The time entries follow from the original velocity martingale and
the exact old momentum equation; spatial observation does not
replace that row. The physical Minty map is S_e=Id+grad U_e.
Push the observed threshold current through (t,x,c)->(S_e(t,x),c).
The vertical component is unchanged as a vector. The horizontal
component is (I+D2 U_e)H_e. Each positive-e map is locally Lipschitz,
so this individual pushforward is a normal current with its actual
pushed boundary. The question is its mass uniformly as e decreases.

The smoothing step above matters. Directly symmetrizing a test of
the unsmoothed physical current after S_e would evaluate that test
at S_e(t,X) and S_e(t,X'), two DIFFERENT positions. The algebra below
instead holds pointwise at the SAME observed x, under one posterior.
There is no silently discarded two-location test error.

## EMD2. Symmetrize the full Hessian contribution exactly

Let (V',B') be an independent copy of the same posterior and set

 W=V-V', vbar=(V+V')/2,
 I=1_(V<c), I'=1_(V'<c),
 Bbar=(B+B')/2, DeltaB=B-B'.

Multiplication of EMD1 by EMD2 gives

 D2 U_e H_e =rho^2 E[B I W(-V',1)]
  =(rho^2/2)E[W(-V' B I+V B'I', B I-B'I')].       (EMD3)

This is the full two-component vector. It does not omit the first
component's extra quadratic term. Since

 B I-B'I'=Bbar(I-I')+(DeltaB/2)(I+I'),
 B I+B'I'=Bbar(I+I')+(DeltaB/2)(I-I'),

the exact decomposition is

 D2 U_e H_e
  =(rho^2/2)E[W Bbar(I-I')(-vbar,1)]
   +(rho^2/4)E[W DeltaB(I+I')(-vbar,1)]
   +(rho^2/4)E[W^2 Bbar(I+I')](1,0)
   +(rho^2/8)E[W^2 DeltaB(I-I')](1,0).             (EMD4)

All expectations in EMD3--4 are posterior expectations at that one
point (t,x). Changing to the Minty image divides the vector density
by the positive physical Jacobian. For its integrated mass, that
Jacobian cancels with the image volume element. Thus EMD4 is also
the correct formula for estimating the pushforward mass.

## EMD3. Three terms have the paid weighted-pressure bound

On any compact threshold interval [-R,R],

 integral |I-I'|dc<=|W|,
 integral (I+I')dc<=4R,
                   |DeltaB|<=2 Bbar.              (EMD5)

The first term of EMD4 is therefore bounded, after c integration,
by a constant times rho^2 E[Bbar W^2(1+|V|+|V'|)]. The third and
fourth terms have an explicit W^2 already and the same type of
bound. The unchanged old part H_e is also uniformly integrable.

These positive quantities have uniform integrated bounds at fixed h.
Their full posterior/Gaussian integral is the actual two-path
weighted tube, with its actual labels. Dominate B+B' by the two
fixed-h temporal suprema. Those suprema have all finite moments;
the WCP/PWM weighted tube moments and the inherited H6 velocity
scope pay Holder, including the first velocity factor above. No
forward semimartingale equation for a nonadapted supremum is used.

Thus the tag-AVERAGE straddling part is paid by genuine positive
weighted pressure. The threshold interval length supplies the extra
velocity gap needed for that payment.

## EMD4. The tag-DIFFERENCE term persists outside both endpoints

The second term of EMD4 is different. Its direct total-variation
upper estimate asks for

 integral dt dx dc rho^2
       E[|W| |DeltaB| (I+I')(1+|vbar|)].            (EMD6)

When c is above BOTH velocities, I+I'=2. There is no shrinking
between-velocity interval to supply another factor |W|. In pressure
notation this is the inverse-gap demand

 integral_(|c|<=R) (|B-B'|/|V-V'|)
                  (I+I')(1+|vbar|) dLambda_e dc,  (EMD7)

up to the explicit fixed factor from Lambda_e=(rho^2/2)W^2 times
the posterior product in physical coordinates. The diagonal itself
has zero numerator in EMD6; EMD7 records the limiting small-gap debt.

Neither boundedness of a truncated B nor finiteness of positive
tagged pressure controls EMD7 uniformly. For the actual entropy tag,
RCT identifies its pressure endpoint values as psi of the temporal
posterior traces. That supplies legitimate values, but no Lipschitz
estimate for their difference in the velocity gap.

EMD6 is a sufficient direct MASS estimate, not a claim that absolute
pairwise integrability is necessary for every possible cancellation
of the vector current. A signed cancellation might produce a finite
lift without that absolute estimate. It must, however, be proved for
this term; the straddling calculation only pays the other three.

## EMD5. The concrete remaining lift problem

FPE now supplies finite physical current and finite physical boundary
for the nonlinear entropy tag. Convolution and each smooth Minty push
preserve that individual normal-current statement. The boundary
measures have their fixed-h mass payment. What is not supplied is
the uniform mass or an alternative compensated compactness argument
for the tag-difference term in EMD4.

Without that step there is no justified normal limiting chart current
to insert into TEC's compact-entropy chain rule. An arbitrary recent-
source restriction of a current would still need its own boundary
proof afterwards. QEV's regular energy carries a vanishing q factor
on the pressure branch, and AGT's value trace does not estimate EMD7.

This calculation also explains why a favorable physical cone alone
does not supply the lift: the inverse Minty direction can magnify
precisely these nearly equal-velocity tag differences on collapsed
or critical spatial fibers. The fixed-h physical source measure is
known, but that geometric mass has not been paid.

Dependencies: FPE's genuine nonlinear phase/threshold balance;
PPA/MEC for the old physical Minty map and posterior pair;
WCP/PWM and RTP for the stated fixed-h positive moment payment;
TTC for the related algebraic tag-asymmetry diagnosis. This is an
exact parked route with a named remaining term, not a target solution.
