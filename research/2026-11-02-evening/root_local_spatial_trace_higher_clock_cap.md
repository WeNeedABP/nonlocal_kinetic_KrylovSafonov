# Higher source caps and local velocity moments improve the spatial trace rate

Date: 2026-11-02. Author: `/root`.
Status: auxiliary candidate; independent audit requested.
This refines PST5 on a FIXED bounded spatial observation window, using
LVM's actual time-collapsed superlinear velocity moment. It gives a stronger
local logarithmic trace, but does not pay the spatial score in the remaining
covariance current.

Inputs are PST's original profile martingale, original same-time sharp
modulus, receiving-ball source and optional postvalue identity; and LVM1--3
at blob `48a07781a46209de2e88237f7ed6ebb6e9072e5c`, independently audited
by the copy agent in `copy_audit_actual_local_velocity_moments.md`.
The actual process keeps its full original row throughout.

## HCT1. A higher cap makes its bad flag arbitrarily rare in R

Fix the physical horizon T. Use exactly PST's source

    A_t^R=sum_(s<=t) omega_R(s,Delta V_s),
    0<=Delta A^R<=1,
    weighted intensity <=a_R=c R^(-sigma),
    B_R=a_R T.

Its actual all-parameter exponential bound is

    E exp(theta A_T^R)<=exp[B_R(exp(theta)-1)], theta>0.

For any fixed integer m>=1 and B_R<=m, take theta=log(m/B_R) to obtain

    P(A_T^R>=m)<=exp(m-B_R)(B_R/m)^m
                         <=C_m B_R^m<=C_(m,T) R^(-m sigma). (HCT1.1)

The case B_R=m follows by the trivial bound if theta=0. Increase the fixed
lower threshold for R so the stated range holds. No exponential-moment
claim for a reverse compensator is used here.

Cap the ORIGINAL event clock using its predictable past flag:

    A_t^(R,m)=integral_(0,t] 1_(A_(s-)^R<m)dA_s^R.

Then A_T^(R,m)<=m+1 pathwise. If M_t=U(t,Z_t) is the original unclipped
profile martingale and I its binary initial label, the optional postvalue
identity gives

    E integral |M_s-I|dA_s^(R,m)
                  <=(m+1)E|M_T-I|<=C_(T,m) alpha.    (HCT1.2)

This includes the terminal overshoot of U. Clipping only decreases the
distance to I and is not declared a martingale.

Let q_R(t,x)=average_(u in B_R) clip U(t,x,u), exactly as in PST. Forward
compensation, with the actual POSTvalue and the predictable cap flag, gives

    integral_0^T E[1_(|V_t|<=R,A_(t-)^R<m)
                          |q_R(t,X_t)-I|]dt
                              <=C_(T,m) alpha R^sigma. (HCT1.3)

Both the original law and the deterministic predictor q_R are unchanged.
The cap changes the testing source only.

## HCT2. Localized classification pays the high-velocity set with q>1

Choose a fixed exponent

    max(1,sigma)<q<min(2,1+sigma),
    beta_loc=q/(sigma+q)>1/2.                         (HCT2.1)

This q is available for every 0<sigma<2. Choose m large enough that
m sigma>=q. For the spatial copy O_x=X_t+G_h^x let p_X,b_X denote its
density and binary posterior, and define, for Q>=1,

    r_Q(t,h)=integral_(|y|<=Q) p_X(t,h,y)b_X(t,h,y)
                                             (1-b_X(t,h,y))dy.

LVM3.4 gives, uniformly in h>0,

    integral_0^T P(|V_t|>R, |O_x|<=Q)dt
                        <=C_T(1+Q)R^(-q).           (HCT2.2)

This is an application of LVM's already justified convolution against a
FIXED h and a FIXED spatial window. It does not replace its time-collapsed
measure by a joint-time density or introduce a moving spatial window.

Use the same nearest-level-set classifier as PST3, with tolerance epsilon.
It is correct if |V_t|<=R, A_(t-)^R<m, |q_R(t,X_t)-I|<=epsilon, and the
copy displacement is smaller than one third of the sharp level-set
separation r_epsilon. Binary Bayes-risk optimality, localized to |O_x|<=Q,
therefore gives

    integral_0^T r_Q(t,h)dt
      <=C_(T,m) alpha R^sigma/epsilon
         +C_T(1+Q)R^(-q)+C_(T,m)R^(-m sigma)
         +T P(|G_h^x|>=r_epsilon/3).                (HCT2.3)

The velocity and saturated-clock flags are discarded BEFORE division by
epsilon. The source error uses HCT1.3 and may be bounded without the output
window because it is nonnegative.

Put S=log(1/h) and epsilon=alpha S/(16sigma). For a fixed sufficiently
large S0 and S0<=S<=sigma/alpha, PST's sharp modulus and a fixed sub-sigma
copy moment give

    P(|G_h^x|>=r_epsilon/3)<=C exp(-c S).

Consequently

    integral_0^T r_Q(t,h)dt
      <=C [R^sigma/S+(1+Q)R^(-q)+R^(-m sigma)+exp(-cS)]. (HCT2.4)

Choose R of order [(1+Q)S]^(1/(sigma+q)), enlarged to its fixed lower
threshold. Since m sigma>=q, all three algebraic terms are bounded by

    C(1+Q)^(sigma/(sigma+q)) S^(-q/(sigma+q)).

Thus on this sharp range,

    integral_0^T r_Q(t,h)dt
       <=C(1+Q)^(1-beta_loc)[log(1/h)]^(-beta_loc).    (HCT2.5)

Constants may depend on T, q, m, the structural row parameters, fixed copy
amplitude, original sharp-modulus prefactor and initial velocity bound.
They do not depend on alpha, h or Q in the stated range.

## HCT3. Finer scales require localized, not falsely global, monotonicity

Unlike the full Bayes risk, r_Q(t,h) need not be monotone in h: changing
the observation noise also changes how much population lies in B_Q.
Here is the precise replacement needed to extend HCT2.5.

For h<h_*:=exp(-sigma/alpha), couple the spatial copies by

    Y_*=Y_h+B,  Y_h=X_t+G_h^x,

where B is independent of (I,Y_h) and has the remaining stable spatial
copy law. The spatial copy convolution semigroup is parametrized by
h^(1+sigma), so this independent increment exists and

    P(|B|>1)<=C h_*^(1+sigma).

Use b_*(Y_*) as a randomized estimator when observing Y_h. Conditional
mean optimality, then |Y_h|<=Q and |B|<=1 => |Y_*|<=Q+1, gives

    r_Q(t,h)<=r_(Q+1)(t,h_*)+P(|B|>1).               (HCT3.1)

The first term is the true coarser posterior risk on B_(Q+1): after the
nonnegative error is enlarged to that coarser window, conditioning on
Y_* is legitimate. This avoids assuming that the fine-window indicator
is measurable with respect to Y_*.

Apply HCT2.5 at S_*=sigma/alpha and integrate in physical time. Together
with HCT2.5 this proves the uniform local trace

    integral_0^T r_Q(t,h)dt
      <=C(1+Q)^(1-beta_loc)
                 { [log(1/h)]^(-beta_loc)+alpha^beta_loc },
                  Q>=1, 0<h<=exp(-S0).              (HCT3.2)

The exponentially small band-tail term has been absorbed in the second
term. In particular the same estimate holds for the localized conditional
velocity information

    J_Q(t,h)=integral_(|y|<=Q) integral
                     |b_Z(t,h,y,z)-b_X(t,h,y)|^2 p_Z(t,h,y,z)dzdy,

because 0<=J_Q<=r_Q pointwise in physical time.

## HCT4. An improved rate, with the precise remaining requirements

The old global trace has logarithmic exponent 1/2. HCT3 has the strictly
larger local exponent beta_loc=q/(sigma+q), at the explicit window cost
(1+Q)^(1-beta_loc). It uses the actual even-row moment estimate, not a
moment assumption added to the target.

The local covariance interpolation supplied by LVM uses exponent

    gamma_loc=1-1/q.

There is a choice of admissible q for which

    beta_loc+gamma_loc>1
      <=> q^2-q-sigma>0.                             (HCT4.1)

Indeed one can choose q>(1+sqrt(1+4sigma))/2 while preserving HCT2.1:
for sigma<=1 its upper endpoint 1+sigma is strictly above that root,
and for sigma>=1 the upper endpoint 2 is strictly above it when sigma<2.

This comparison would be useful for a CRITICAL logarithmic-scale band
estimate having gamma_loc and a genuine dyadic information increment.
It does not itself provide such an estimate. Two exact obligations remain:

* LVM's presently proved local current bound has the spatial score
  h^(-1-1/sigma), not the critical factor 1/h.
* Its conditional information J is not automatically the decrement of
  one spatial Bayes risk across adjacent copy scales. The full observed
  velocity may reveal a hidden correlation that finer spatial observation
  has not captured.

Neither issue may be removed by renaming J or invoking the abstract
summability threshold. The new rate strengthens a verified input to that
prospective route; it does not close the weighted current of EWR/LVM,
prove a target estimate, or give an admissible counterexample.

## HCT5. The same local rate holds for outgoing observations on a wider wedge

This extension was derived after the independent audit of HCT1--4. It
uses LVM's actual, UNSMOOTHED time-collapsed local moment, and does not
assume a supercritical velocity moment conditional on the outgoing
observation.

Fix a structural C0>0. Let N_a be an independent isotropic spatial stable
noise with characteristic exponent a c_(d,sigma)|xi|^sigma, and observe

    S_(t,h,a)=X_t+h V_t+N_a,       0<a<=C0 h^sigma.

The natural future-position copy a=A h^(1+sigma)/(1+sigma) is included
for all sufficiently small h. More generally the amplitude a is independent
of h throughout the stated wedge. Let r_Q^out(t,h,a) be the binary Bayes
risk restricted to |S_(t,h,a)|<=Q. For the same q and m as in HCT2,

    integral_0^T r_Q^out(t,h,a)dt
       <=C(1+Q){[log(1/h)]^(-beta_loc)+alpha^beta_loc},
       Q>=1, 0<h<=exp(-S0), 0<a<=C0 h^sigma.         (HCT5.1)

Here S0 and C are structural with the same fixed-T qualifications as
before. In particular the estimate is uniform in the independent amplitude
inside this wedge. The linear Q dependence is retained rather than claiming
the sharper window optimization of HCT2.5 for this additional geometry.

Proof. Put S=log(1/h), theta=min(S,1/alpha), choose

    epsilon=alpha theta/[16(1+sigma)],
    R of order theta^(1/(sigma+q)),

enlarged to the fixed source and initial-velocity thresholds. The original
sharp spatial modulus gives level-set separation

    r_epsilon>=c exp(-theta/4)>=c h^(1/4).

Since R grows at most polynomially in S, hR<=r_epsilon/8 for all S>=S0.
Thus the same classifier is correct on the old source-good event whenever
|N_a|<=r_epsilon/8: the total spatial perturbation is then at most
r_epsilon/4, below the classifier's safe radius r_epsilon/3. The
additional ballistic displacement hV is paid on |V|<=R.

For the bad-velocity contribution in the LOCAL output window, split into
three cases. The actual weak critical tail gives

    integral_0^T P(|V_t|>1/h)dt<=C h^sigma.

The stable noise tail gives P(|N_a|>1)<=C a<=C h^sigma. On the remaining
case, |S_(t,h,a)|<=Q, |V_t|<=1/h and |N_a|<=1 imply |X_t|<=Q+2. Hence
LVM2.2 gives

    integral_0^T P(R<|V_t|<=1/h, |S_(t,h,a)|<=Q,
                                      |N_a|<=1)dt
       <=R^(-q) E integral_0^T |V_t|^q 1_(|X_t|<=Q+2)dt
       <=C(1+Q)R^(-q).                              (HCT5.2)

This step uses a fixed spatial window for the actual collapsed moment.
It does not claim that |S|<=Q alone bounds X or that the outgoing posterior
has a q-th velocity moment.

Finally, for any fixed 0<kappa<sigma,

    P(|N_a|>r_epsilon/8)
       <=C a^(kappa/sigma)r_epsilon^(-kappa)
       <=C h^(3kappa/4).

HCT1.3 and the higher-cap tail therefore yield

    integral_0^T r_Q^out dt
       <=C[R^sigma/theta+(1+Q)R^(-q)+R^(-m sigma)
                                           +h^sigma+h^(3kappa/4)]
       <=C(1+Q)theta^(-beta_loc).

Since theta^(-beta_loc)=max(S^(-beta_loc),alpha^beta_loc), this proves
HCT5.1 also beyond the uncapped sharp logarithmic range. No monotonicity in
the h-dependent latent shear has been invoked. The extension supplies a
local risk input for the outgoing isotropic response estimate; its genuine
amplitude/shear debit still needs a separate proof.
