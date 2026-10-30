# Uniform time-erased spatial minorization and stationary density lower bounds

Date: 2026-10-30. Author: `/root/scalar_defect`.
Status: complete actual-law candidate; author reconstructed, independent audit
requested. The primitive-crossing minorization was proposed by `/root` and
is proved here with an explicit bounded-path receiving event.

Dependency: SAE, `scalar_stationary_spatial_equivalence_and_tags.md`, frozen
`21b006a66e56446b271a1c868f7e213fa2f086e4`, especially its actual conditional
noise estimates and literal finite receiver. SAE was independently audited
in `current_audit_stationary_spatial_equivalence.md`, blob
`7ce85ff96da9b2c35680a9d01f108d05784b68d1`.

This is a TIME-ERASED lower bound. It does not assert a joint dt dx
minorization or an endpoint minorization on arbitrary measurable sets.
Genuine stationarity converts it into a spatial density lower bound.

## UTM1. Uniform conditional occupation lower bound

Fix d=1, 0<sigma<2, 0<lambda<=Lambda and beta,kappa>=0. Let an existing
conservative actual kinetic law satisfy

    dX=(V-kappa X)dt,       dV=-beta Vdt+dM,

with no continuous velocity martingale, zero symmetric-truncation drift
for M, and predictable increment-even jump multiplier in [lambda,Lambda].
For every initial radius R0<infinity, spatial radius R<infinity and
available duration T>0, there is c>0, depending only on these data and
the structural parameters, such that for every Borel E subset [-R,R],

    E[integral_0^T 1_E(X_t)dt | F_0] >= c |E|
                  on {|X_0|,|V_0|<=R0}.                 (UTM1.1)

The same statement holds from any bounded stopping time with that future
duration available. Neither an initial density nor any moment is assumed.
The constant is uniform over actual predictable rows and all retained past.
The original kinetic law beta=kappa=0 is included.

## UTM2. A bounded-path version of SAE reachability

Fix two target intervals outside [-R,R], for example small intervals
centered at `y_-=-R-2` and `y_+=R+2`, both of radius r=1/4. We prove that
there are a common h in (0,T], p>0 and L<infinity such that, from every
initial state in the R0 box, each target has an event G_+ or G_- with

    P(G_+ | F_0)>=p,       P(G_- | F_0)>=p,
    X_h in O_+ on G_+,     X_h in O_- on G_-,
    sup_(0<=t<=h)|V_t-kappa X_t|<=L on either event.   (UTM2.1)

Here and below h can be any sufficiently small fixed duration. Constants
for the two targets are replaced by their minimum or maximum as appropriate.

Use SAE's impulse response

    A(u)=integral_0^u e^(-kappa(u-s))e^(-beta s)ds.

Choose h<=min(T,1) sufficiently small that the conditional maximal OU
velocity-noise bound on a duration h is at most 1/4 at threshold one,
and also h<=r/8. The same estimate holds after a stopping time. Let
K be the compact box with radius `K0=2R0+2`, and let eta be its first
exit time. Its initial state is strictly inside K. On the event that
the OU velocity-noise supremum before h is at most one, the path remains
in K before the prescribed receiving jump, exactly as in SAE2. In
particular the unconditional exit probability before any t<=h/2 is
at most 1/4, uniformly on the initial box.

For a chosen target y, retain SAE's finite receiver center and width

    w_*(t,x,v)=[y-e^(-kappa(h-t))x]/A(h-t)-v,
    d=r/(8h),                 0<t<h/2,

on the compact departure box. Its possible marks lie in [-B,B] for a
finite structural B. Choose q>0 with

    q/(2d)<=lambda B^(-1-sigma),        qh/2<=1/4.

Thin the ACTUAL jump measure using this uniform receiving interval,
but activate the finite channel only before the first compact exit:

    J_t(dw)=q 1_(0<t<h/2)1_(t<=eta)
              (2d)^(-1)1_(|w-w_*(t,X_(t-),V_(t-))|<d)dw. (UTM2.2)

The indicator `1_(t<=eta)` is predictable: it is left-continuous and
adapted. Its departure state is in the closed compact box, including
at an exiting jump. The received overshoot is not discarded. The
subkernel is dominated by the full lower stable bound and has total
rate at most q.

Let tau be the first selected point. Stopped compensation gives

    P(tau<=h/2 | F_0)
       =q E[integral_0^(h/2)1_(N_(t-)=0)1_(t<=eta)dt | F_0]
       >=qh/4.                                           (UTM2.3)

Indeed the exit probability is at most 1/4, and a previous selected
point has probability at most qh/2<=1/4. Every selected first point
therefore occurs with the entire pre-birth path in K. Its mark is
bounded by B, so after birth `|V_tau|<=K0+B` and `|X_tau|<=K0`.

Conditional on the full receiving state, require the subsequent OU
velocity-noise supremum up to h to be at most one. This event has
conditional probability at least 3/4. The terminal position noise is
then at most h<=r/8, because it is the exponentially damped integral
of that velocity noise. The selected deterministic endpoint was already
within r/8 of y. Thus the terminal position lies in the target interval.

On the same post-birth event,

    sup_(tau<=t<=h)|V_t|<=K0+B+1,
    sup_(tau<=t<=h)|X_t|<=K0+h(K0+B+1).

Together with the pre-birth compact path this supplies the deterministic
speed bound

    L=K0+B+1+kappa[K0+h(K0+B+1)].

Equation UTM2.1 follows, for example with p=qh/8. Taking a common
upper bound B and a common smaller q gives the same p,L for both target
intervals. Auxiliary thinning only labels original jumps; the path law
has not changed, and the future noise is controlled on that actual law.

## UTM3. Crossing a primitive pays the entire measurable target set

For a Borel E subset [-R,R], write m=|E| and set

    Phi_E(x)=integral_(-infinity)^x 1_E(y)dy.

If m=0 the claim is immediate. Otherwise Phi_E is bounded and
one-Lipschitz, equals zero on the left target interval, and equals m
on the right target interval. Choose the right target when
`Phi_E(X_0)<=m/2`, and the left target otherwise. This choice is
F_0-measurable. Conditioning on that choice in UTM2 preserves the
same constants; it does not reveal any future information.

The chain rule justified by the one-dimensional area formula in SAE3
gives pathwise

    |Phi_E(X_h)-Phi_E(X_0)|
         <=integral_0^h 1_E(X_t)|V_t-kappa X_t|dt.

On the chosen good event the left side is at least m/2 and the speed
is at most L. Consequently

    integral_0^h 1_E(X_t)dt>=m/(2L).

Its conditional probability is at least p. Taking conditional expectation
and then increasing the time interval from h to T proves UTM1.1 with
`c=p/(2L)`. The constants do not depend on the shape, density points,
or number of components of E. No endpoint density on E has been used.

## UTM4. All-order stationary phase tightness without initial moments

Now require beta,kappa>0 and genuine one-time phase stationarity, with
stationary probability pi. For every 0<p<sigma there is a structural
constant C_p such that

    integral (|x|^p+|v|^p)pi(dx,dv)<=C_p.             (UTM4.1)

The velocity mild formula is

    V_t=e^(-beta t)V_0+integral_0^t e^(-beta(t-s))dM_s.

The integral has effective stable time at most `1/(sigma beta)`, so
the usual even large-jump/small-martingale split bounds its p-moment
uniformly in t. The decaying initial term tends to zero in probability.
Stationarity and lower semicontinuity of moments therefore give the
uniform p-moment of pi_V, without a moment premise on V_0.

For the spatial coordinate use the JOINT mild formula directly:

    X_t=e^(-kappa t)X_0+A(t)V_0
                            +integral_0^t A(t-s)dM_s. (UTM4.2)

Because beta,kappa>0, `A(u)<=C(1+u)e^(-c u)` for structural c>0.
Thus `integral_0^infinity A(u)^sigma du<infinity`, and the stochastic
integral in UTM4.2 has uniformly bounded p-moment by the same split.
Both initial terms tend to zero in probability, even if their original
moments were infinite. The stationary law and lower semicontinuity
give the desired spatial moment.

In particular this proof is valid for p<1. It does NOT apply Minkowski
to an ordinary time integral at those exponents. Choosing, for example,
p=sigma/2 and then a sufficiently large structural R_* yields

    pi{|X|,|V|<=R_*}>=1/2.                            (UTM4.3)

## UTM5. Uniform local stationary density lower bound and overlap

Apply UTM1 with initial radius R_*, a fixed available duration such as
T=1, and a fixed spatial radius R. Integrating its conditional lower
bound and using UTM4.3 gives

    pi_X(E)=E integral_0^1 1_E(X_t)dt
                                    >=c_R |E|,
                         every Borel E subset [-R,R], (UTM5.1)

where c_R>0 is structural. The equality uses one-time stationarity only.
Combined with SOA's spatial absolute continuity, this proves

    d pi_X/dx >=c_R                 for a.e. x in [-R,R]. (UTM5.2)

QSP supplies the independent uniform local weak-Lp upper estimate. The
new lower estimate is uniform over all existing stationary actual rows
and laws with the same structural parameters, including history-dependent
rows. Its constant may be small; no sharp size is asserted.

Two such stationary spatial probabilities mu_0,mu_1 therefore have

    integral min(dmu_0/dx,dmu_1/dx)dx >=2R c_R.        (UTM5.3)

For priors p_0,p_1>0 with p_0+p_1=1, their mixture's posterior bit
variance satisfies

    E Var(I|X)
       =integral [p_0 r_0 p_1 r_1/(p_0 r_0+p_1 r_1)]dx
       >= R c_R min(p_0,p_1)>0.                     (UTM5.4)

Here `ab/(a+b)>=min(a,b)/2` proves the last bound. Adding independent
spatial observation noise cannot lower this risk. Thus a genuinely
stationary retained bit has a structural positive spatial information
gap whenever both prior probabilities are bounded away from zero.

## UTM6. Scope relative to the exact research target

UTM1 is a uniform lower minorization of time-ERASED spatial occupation
for every conservative actual one-dimensional kinetic law in this class.
It is compatible with phase-singular occupations and with failure of
full phase minorization. It also does not turn an open-endpoint access
estimate into an arbitrary measurable endpoint density estimate.

UTM5 uses stationarity to convert this time integral into the same
spatial marginal at each physical time. Without stationarity, overlapping
time-erased spatial occupations may still have disjoint physical-time
decoders. The ancient sharp family has not been stationarized in a way
that preserves its spatially readable bit. The theorem closes the
stationary version of that communication question, while leaving this
precise original-family reduction unresolved.
