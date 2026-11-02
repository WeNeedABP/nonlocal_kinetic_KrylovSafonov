# A uniform spatial-only copied trace from the original profile and capped receiving clocks

Date: 2026-11-02. Author: `/root/copy_current`.
Status: complete auxiliary candidate; independent audit requested.
The main, stronger result is PST5: the spatial-only risk is uniformly
O((log(1/h))^(-1/2)) on the sharp range, by capping ONE actual receiving
clock. The weighted-clock capping proposal and its fixed-threshold sharpening
were supplied by `/root` and independently reconstructed here. The underlying
capped-count principle already appears in OLU, as reconciled below.
PST1--4 preserve the earlier
all-parameter Poisson derivation, which gives a valid but weaker diagonal
rate. Both pay SFT's lower conditional-velocity-information face. The
remaining signed transport/copy combination and its other true faces are
not estimated here.

The actual weighted event clock and its canonical reverse compensator are
distinct. The all-parameter argument in PST1 uses Poisson exponential moments
of the ACTUAL clock. The stronger PST5 instead caps that actual clock
pathwise and discards its rare saturated flag before the classifier's
threshold division. No exponential moments are needed in PST5.

Dependencies: the EXACT original MRP continuous profile martingale and its
terminal bounded-error/overshoot estimates, preserved by EPM; SCT's optional
postvalue source identity; EBR3's actual weak critical stable tail; the
standard reflected stable copy SFC and its spatial marginal. No ordinary
phase density, conditional velocity density, or regularity of the actual
spatial posterior is assumed. The proof also works with MRP's original
predictable row before EPM selection.

## PST1. One bounded-jump actual source has all positive exponential moments

Let N(dt,dw) be the actual velocity jump measure with original predictable
compensator K_t(w)dw dt. Choose a predictable mark weight 0<=omega_t(w)<=1,
and let

    A_t=integral_(0,t] integral omega_s(w)N(ds,dw).

Suppose its forward weighted intensity is bounded by a deterministic a:
integral omega_t(w)K_t(w)dw<=a. Put B=aT. Weighted small jumps may be
infinite in number; their sum is finite almost surely. For every theta>0,

    E exp(theta A_T)<=exp(B(e^theta-1)),
    E A_T^2<=B+B^2.                                  (PST1.1)

For the first inequality, e^(theta y)-1<=(e^theta-1)y on 0<=y<=1.
The jump exponential supermartingale has predictable cumulant bounded by
B(e^theta-1). Prove this first on finite annuli and stopped clocks and pass
by Fatou. The second inequality follows directly from the jump square formula:
the squared jumps cost at most B and the compensator term
2E integral A_- dA is at most a^2T^2. These are properties of the ORIGINAL
event clock. No analogous all-theta assertion is made for a reverse clock.

Let M be the original square-integrable profile martingale, I its retained
initial binary label, and F=clip_[0,1]M. Write

    chi=|F_T-I|<=1, d=E chi,
    delta=dist(M_T,[0,1]), eta_over=||delta||_2.

The optional postvalue identity in SCT and the predictable finite-variation
product formula give

    E integral |M_t-I|dA_t<=E |M_T-I|A_T
                             =E chi A_T+E delta A_T.  (PST1.2)

In fact choose the optional sign H_t=sgn(M_t-I); then
E integral H_t(M_t-I)dA_t=E[(M_T-I)integral H_t dA_t],
and take absolute values. Its integrability follows from square integrability
of M_T and A_T, localization, and the maximal inequality for M.

For d>0, the probability density chi/d has entropy at most log(1/d).
Jensen's exponential inequality and PST1.1 yield, for EVERY theta>0,

    E chi A_T <= (d/theta)[log(1/d)+B(e^theta-1)],
    E delta A_T<=eta_over sqrt(B+B^2).                (PST1.3)

The term with chi is zero when d=0.

In the sharp family d<=C alpha and eta_over<=C alpha. Put

    ell_alpha=log(e/alpha), ell2_alpha=log(e+ell_alpha).

For B bounded above by a fixed constant, choose
theta=(1/2)log(e+ell_alpha). The entropy numerator is at most
C alpha ell_alpha and the Poisson numerator is at most
C alpha B sqrt(e+ell_alpha). Thus

    E integral |M_t-I|dA_t
       <= C alpha ell_alpha/ell2_alpha
                         +C alpha sqrt(B+B^2).        (PST1.4)

The constant is uniform over B in that fixed bounded interval. This
improves the fixed-parameter alpha log(1/alpha) trace by a diverging
loglog denominator. Clipping has not been declared a martingale.

## PST2. Cancel the actual row to sample a uniform receiving ball

For R>=1, put

    c_R=lambda(2R)^(-d-sigma),
    a_R=c_R |B_R|=c_(d,sigma)lambda R^(-sigma).

At actual prevelocity v define the mark weight

    omega_R(t,w)= c_R 1_(|V_(t-)|<=R, |V_(t-)+w|<=R)/K_t(w).  (PST2.1)

Here K_t(w) is the FULL jump-density coefficient including |w|^(-d-sigma).
On the indicated set |w|<=2R, the original lower bound makes omega_R<=1.
Its weighted forward intensity is exactly

    integral omega_R K_t dw=a_R 1_(|V_(t-)|<=R)<=a_R. (PST2.2)

Thus A^R, the actual weighted sum of these jumps, satisfies PST1 with
B_R=a_RT<=C for all R>=1. It includes arbitrarily small jumps, with
summable weights. No row is removed, no test generator is substituted,
and omega_R need not be even: it is a source sampling weight, not a new row.

Let U(t,x,v) be the original globally continuous profile, with
M_t=U(t,X_t,V_t), and define the DETERMINISTIC spatial predictor

    q_R(t,x)=|B_R|^(-1) integral_(B_R) clip U(t,x,u)du. (PST2.3)

At a physical jump X is continuous. Forward compensation, now with the
actual POSTvalue of F=clip U, gives exactly

    E integral |F(t,Z_t)-I|dA_t^R
       =a_R integral_0^T E[1_(|V_t|<=R)
                  |q_R(t,X_t)-I|]dt.                (PST2.4)

The equality after velocity averaging uses I in {0,1} and F in [0,1], so
absolute error is linear in F for each fixed I. Since clipping decreases
distance to I, PST1.4 proves

    integral_0^T E[1_(|V_t|<=R)|q_R(t,X_t)-I|]dt
       <=C alpha[R^sigma ell_alpha/ell2_alpha
                                      +R^(sigma/2)+1]. (PST2.5)

The constants are independent of R>=1 and alpha in the fixed MRP range.
The overshoot term uses a_R^(-1)sqrt(a_RT+(a_RT)^2)
<=C(R^(sigma/2)+1). This explicitly pays the original unbounded profile.

The original same-time sharp modulus, possibly with a fixed exp(C0 alpha)
prefactor, gives the SAME spatial modulus for this receiver average:

    |q_R(t,x)-q_R(t,y)|
           <=exp(C0 alpha)|x-y|^(alpha/(1+sigma)).    (PST2.6)

This is true for every R, including the slowly increasing radii chosen
below. It is not a regularity statement about m(t,x)=E[I|X_t=x].

## PST3. A spatial-only classifier at a polynomial copied horizon

Let G_h^x be the spatial marginal of the standard reflected stable copy.
For any fixed 0<kappa<sigma,

    E|G_h^x|^kappa=C h^(kappa(1+1/sigma)).             (PST3.1)

This follows directly from its isotropic stable law and exact scaling;
only a subcritical moment is used. Define the actual observed spatial risk

    R_X(t,h)=E Var(I|X_t+G_h^x).

For 0<epsilon<=1/8, the closed near-zero and near-one sets of q_R(t,.)
have Euclidean separation at least

    r_epsilon=[(1-2epsilon)e^(-C0 alpha)]^((1+sigma)/alpha)
       >=exp[-(1+sigma)C0-4(1+sigma)epsilon/alpha].    (PST3.2)

Classify X_t+G_h^x by the nearer of these sets. If one is empty use the
other constant label. The classifier is correct whenever
|V_t|<=R, |q_R(t,X_t)-I|<=epsilon, and |G_h^x|<r_epsilon/3.
The sets and their distance functions are measurable because q_R is
continuous in (t,x); compact-ball minimization verifies joint measurability.
Bayes-risk optimality and Markov's inequality therefore give

    integral_0^T R_X(t,h)dt
       <= epsilon^(-1) integral_0^T
                 E[1_(|V_t|<=R)|q_R(t,X_t)-I|]dt
          +integral_0^T P(|V_t|>R)dt
          +T P(|G_h^x|>=r_epsilon/3).                (PST3.3)

The velocity-tail event is kept SEPARATE from the epsilon-Markov estimate;
dividing that tail by epsilon would lose the result.

Set h=alpha^p for ANY fixed p>0 and

    epsilon=alpha log(1/h)/(16sigma).

For small alpha it is at most 1/8. Equations PST3.1--2 make the noise term
at most C h^c, where c=3kappa(1+sigma)/(4sigma)>0. EBR3 gives the genuine
velocity tail at most C R^(-sigma), for R above the fixed initial threshold.
Combining with PST2.5 yields

    integral_0^T R_X(t,alpha^p)dt
       <=C_p [R^sigma/ell2_alpha
               +(R^(sigma/2)+1)/ell_alpha
               +R^(-sigma)+alpha^(pc)].             (PST3.4)

Choose R^sigma of order sqrt(ell2_alpha), enlarged to the fixed initial
threshold. Then

    integral_0^T R_X(t,alpha^p)dt
       <=C_p ell2_alpha^(-1/2)+C_p alpha^(pc) ->0.    (PST3.5)

This is a UNIFORM spatial-only trace on an explicit alpha-dependent copied
horizon. All dependence on p, the fixed horizon, structural parameters,
sharp-modulus prefactor and initial velocity support is retained.

## PST4. The lower conditional-velocity-information face is paid

In SFT6 let E_Z(t,h) and E_X(t,h) be the immutable-label information under
the full joint phase copy and its spatial marginal, and let J=E_Z-E_X>=0.
Since E_Z<=E I^2=E I,

    0<=J(t,h)<=E I-E_X(t,h)=R_X(t,h).

Consequently, for every fixed p>0,

    integral_0^T J(t,alpha^p)dt
       <=C_p ell2_alpha^(-1/2)+C_p alpha^(pc) ->0.    (PST4.1)

This supplies the rate that SFT7 explicitly did not infer from J(t,0).
Take p<sigma/[2(sigma+1)] to use it simultaneously with SFT's actual-exit
radius diagonal and its vanishing transport-covariance error. The predictor
q_R is the receiver average of the SAME original sharp U; the current
readout, actual law and initial binary label are not changed.

The other three J faces, the positive spatial copy debit, and the coarse
spatial transport commutator are still present. In particular this does
not establish a favorable sign on their combined expression or prove
positive structural communication. It pays the microscopic spatial trace
without asserting a sharp modulus for the ordinary spatial posterior.

## PST5. Capping the actual source gives a stronger UNIFORM spatial trace

This improvement is due to `/root`'s capped-source proposal. Keep exactly
the original weighted clock A^R of PST2; do NOT change the physical law.
Its forward intensity is a_R 1_(|V_(t-)|<=R), so

    E A_T^R<=a_RT<=C R^(-sigma).

Use the predictable past flag and the capped source functional

    A_t^(R,cap)=integral_(0,t] 1_(A_(s-)^R<1)dA_s^R.

Every jump of A^R has size at most one. Thus A_T^(R,cap)<=2 pathwise,
including a possible final overshooting source jump. Continuous passage
through the threshold, if any, also satisfies this bound. The flag is
predictable and changes only source sampling; the original process still
retains ALL its jumps.

SCT's optional postvalue identity now gives the direct O(alpha) trace

    E integral |M_t-I|dA_t^(R,cap)
       <=2E|M_T-I|<=C alpha.                         (PST5.1)

The last bound includes the original profile overshoot, since MRP gives
E|M_T-I|<=E|clip M_T-I|+E dist(M_T,[0,1])<=C alpha.
There is no logarithmic or unbounded-count loss here.

The predictable cap flag does not depend on the current receiving mark.
Therefore the exact kernel cancellation in PST2.4 still factors it out:

    a_R integral_0^T E[1_(|V_t|<=R,A_(t-)^R<1)
                         |q_R(t,X_t)-I|]dt<=C alpha. (PST5.2)

This equality uses the ACTUAL incoming prior, receiving field, permanent
label, and past flag. It neither conditions the entire law on the cap
event nor constructs a fresh dynamics from its surviving population.

The discarded source flag has the elementary bound

    integral_0^T P(A_(t-)^R>=1)dt
         <=T P(A_T^R>=1)<=T E A_T^R<=C R^(-sigma).    (PST5.3)

Run the SAME spatial classifier as PST3, now on the good set
{|V_t|<=R,A_(t-)^R<1}. Both bad flags are discarded BEFORE dividing by
epsilon. Combining PST5.2--3, the genuine velocity tail, and PST3's noise
estimate gives, for h=e^(-S) and epsilon=alpha S/(16sigma),

    integral_0^T R_X(t,e^(-S))dt
       <=C [R^sigma/S+R^(-sigma)+e^(-cS)],
         S_0<=S<=sigma/alpha.                        (PST5.4)

All constants are independent of alpha,S,R above their fixed thresholds.
The upper S range keeps epsilon<=1/16, where the separation estimate is
valid. The lower threshold S_0 is structural and allows R to exceed the
fixed initial-velocity threshold. Choose R^sigma=sqrt(S). Then

    integral_0^T R_X(t,e^(-S))dt<=C S^(-1/2),
                       S_0<=S<=sigma/alpha.          (PST5.5)

For S>sigma/alpha, monotonicity of this actual spatial stable observation
channel gives the additional bound C sqrt(alpha). In particular the useful
all-S version is

    integral_0^T R_X(t,e^(-S))dt
                        <=C[S^(-1/2)+sqrt(alpha)],  S>=S_0. (PST5.6)

The observation is monotone because its spatial stable noise time is
A h^(1+sigma)/(1+sigma); decreasing h removes an independent stable
increment. No monotonicity of the ORIGINAL physical evolution is asserted.

For EVERY fixed p>0, h_alpha=alpha^p lies in PST5.5's range for small alpha.
Thus PST4 improves to

    integral_0^T J(t,alpha^p)dt
       <=integral_0^T R_X(t,alpha^p)dt
       <=C_p [log(1/alpha)]^(-1/2) ->0.              (PST5.7)

This is simultaneous with SFT7's explicit exit-radius diagonal when
0<p<sigma/[2(sigma+1)]. More generally,

    lim_(S->infinity) limsup_(alpha->0)
          integral_0^T R_X(t,e^(-S))dt=0.

The construction gives a sharp spatial predictor ONLY on an actual good
source-sampling subset, with both discarded events paid explicitly. It
does not assign regularity to m(t,x), infer a density, or remove the
remaining coarse transport, positive copy debit, and three other J faces.

## PST6. Precise inherited provenance and what is new here

After deriving PST5, the following complete saved sources were retrieved
and read to reconcile its scope:

- LSP, `../../limiting_spatial_label_partition_20261027a.md`, blob
  `fc5d60fc9df3e06617f88ccbd0804a31ef7549d0`.
- OLU, `../2026-10-29-window/binary_original_law_spatial_tag_upgrade.md`,
  blob `dff516979027fa63cb85d0d789f7e5fd17514f06`.

OLU already records only the first n events of a fixed globally positive
finite channel, pays their original-martingale receiver error by O(n alpha),
and discards the count tail before spatial classification. Its original-law
rate is [ell(S)/S]^(beta/(d+sigma+beta)), where ell(S) is of order
log(S)/loglog(S). It already passes actual tagged path/control compactness
to obtain a spatially readable nontrivial immutable label in an original-row
limit. That qualitative compactness conclusion is NOT new in this note.

PST5 uses a different adaptive weighted receiver: it exactly cancels K on
two expanding velocity balls, so its rate decreases as R^(-sigma).
A fixed cap at one then has a discarded probability of that SAME order,
and its receiver volume cancels the dimension factor. Together with the
actual weak-critical stable tail this gives the stronger uniform S^(-1/2)
rate, without a growing count cap. The compatible stable spatial observation
also makes the result directly applicable to SFT's conditional-velocity
information face. These are the quantitative and interface improvements.

The rate alone does not cross the OVP band-summability threshold. For its
exponent gamma=sigma/(2d+3sigma+2), a dyadic logarithmic block estimated by
Holder costs at best C S^(1-gamma)R(S); R(S)<=C S^(-1/2) gives
C S^(1/2-gamma), which is not summable as S doubles. Even an otherwise
available square-root-debit estimate with gamma=1/2 would be borderline
at this rate. No improved microscopic absolute-current budget is inferred
solely from PST5; the original-profile NBM budget remains the valid one.
