# A constant-row logarithmic envelope and its double-logarithmic gap

Date: 2026-11-04. Author: `/root`. Abbreviation: CLG.
Status: auxiliary construction and parameter tradeoff; independent audit
requested. No unrestricted target conclusion is asserted.

This tests whether positive logarithmic native fields allow the entire
row to be replaced by one additive stable driver, avoiding a small-core
communication problem. They do allow that replacement with an explicit
error. The deterministic shared-profile gain then has only a
double-logarithmic size, while the error grows as a positive power.

Inputs read: NCI, NPL, IWB/LSCN, KJS, JSE and OEG. The inherited QLE
(`research/2026-11-01-window/direct_quadratic_log_envelope_exact_constraint.md`,
blob `b2a9610e7469c25ea8962fbb8cd020fe338aaf1d`) already retains the
nonlinear log receiving residual; its velocity-only mixed transport is
replaced here by the inherited Galilean joint geometry. RNC and SLE
were also read; this argument does not replace shared initial data by
their universal pointwise supremum before evolution.

## CLG1. Positive native pair and the exact sign

Work on a FIXED native actual-time horizon [0,T] and its future buffer.
Take the positive complementary fields

    u_0=W+alpha P,       u_1=1-W+alpha P,

provided by NPL/IWB or LSCN, with P>=1, u_i>=alpha, and
|(T+L_k)u_i|/u_i<=C_T on valid native sources. The original receiving
values and the native vanishing source remainder are retained. Put

    F_i=-log u_i,       h_alpha=log(1/alpha).

Then F_i<=h_alpha, and in the native convention

    T F_i >= integral [exp(F_i(v)-F_i(v+w))-1] k(w) nu(dw)-C_T.
                                                        (CLG1)

The integral is paired evenly. Its sign follows directly from
T u_i=-L_k u_i+source. It is the lower native-time inequality, not
the upper inequality in the original forward convention.

Use the joint sup envelope

    G_i(t,x,c)=sup_(a,w) {F_i(t,x+a+tw,c+w)
                           -B(|a|^2+|w|^2)},    B>=1.     (CLG2)

At an active native input, joint transport gives T_c G_i>=T_v F_i.
The common input/output velocity increment preserves the penalty, so
G_i(c+q)-G_i(c)>=F_i(v+q)-F_i(v). Thus CLG1 transfers with the
nonlinear exponential term evaluated on G_i in the favorable direction.
The output envelope obeys

    delta_q^2 G_i >= -2B(1+t^2)|q|^2.                     (CLG3)

## CLG2. Replace the ENTIRE row by a constant upper row

Fix u=Lambda+lambda/2 and use the additive kinetic stable generator L_u.
Let z=(delta_q^2 G_i)/2. Pairing the two exponentials and using their
arithmetic-geometric mean, the combined integrand in T G_i+L_u G_i
is bounded below by

    k(q)(exp(-z)-1)+u z.                                  (CLG4)

For z>=0 this is nonnegative, since exp(-z)-1>=-z and u>=k.
For z<0 it is bounded below both by -(u-lambda)|z| and by a
structural negative constant: the function
lambda(exp(y)-1)-u y has a finite minimum on y>=0. From CLG3,

    k(q)(exp(-z)-1)+u z
          >=-C min{B(1+t^2)|q|^2,1}.                      (CLG5)

Integrating gives the exact order of the replacement debit:

    T G_i+L_u G_i >=-C_T(1+B^(sigma/2)).                   (CLG6)

Indeed the radial integral of min{b r^2,1} r^(-1-sigma) is a
finite structural constant times b^(sigma/2). No derivative or
factorization of the original row is used.

The actual output law in CLG6 is simply X'=C with one constant
isotropic stable velocity driver, the SAME row for both labels.
This is a fresh inequality on this law, not an old-law estimate.

### Native and nonsmooth interfaces

At fixed alpha,B,T, confinement gives compact active input sets.
Use finite-native classical input compacts and receiving margins as
in JSE. The lower nonlinear source inequality extends from ordinary
equation points through finite classical receiving extremals. Its
omitted negative exterior integrand is bounded below by -1, and hence
costs only C R^(-sigma). Positive exterior contributions are favorable.
The original bounded-polynomial receiving family also makes the full
nonlinear log expression integrable before this passage.

The joint envelope is locally Lipschitz and semiconvex in phase, so its
constant-row generator is locally integrable by the measure-Hessian
argument used in OEG. After the usual distant auxiliary cutoff with
its vanishing receiving error, mollify the LINEAR inequality CLG6.
The constant generator commutes with convolution; the transport
commutator tends to zero. Ordinary Dynkin then passes to the envelope
using positive-time absolute continuity of this additive kinetic law.
The true exit value is retained. Its stable moments and the logarithmic
growth of F_i pay removal of the cutoff and localization.

Writing D_i=h_alpha-G_i>=0, the original common compact receiving
initialization gives E D_i(0)<=C_T: Jensen's inequality bounds
E log(u_i/alpha) by log E(u_i/alpha). Consequently

    E D_i(t)<=C_T(1+B^(sigma/2)),
    E integral_0^T D_i(t,X_t,C_t)dt<=C_T(1+B^(sigma/2)).    (CLG7)

The constants are independent of alpha and the native realization
index after their stated limits, but may depend on the fixed horizon.

## CLG3. The common-profile gap is double logarithmic

Consider the two active inputs z_0,z_1 at one output center and time.
Put a_i=u_i(z_i)/alpha>=1 and let d be their same-time kinetic
distance. For d<=1, the sharp modulus gives

    a_0+a_1 >= 2+(1-d^alpha)/alpha.

Here the common barriers contribute at least 2, and the original
complementary values contribute 1+W(z_0)-W(z_1)>=1-d^alpha.
Since (a_0-1)(a_1-1)>=0,

    log a_0+log a_1 >= log[1+(1-d^alpha)/alpha].             (CLG8)

The sum of their quadratic penalties is at least half the squared
difference of their shifts times B. On the fixed time strip, KJS's
phase geometry gives a lower bound c_T B d^(2p) when d<=1,
where p=1+sigma. If d>=1 it gives at least c_T B. Thus, after the
native-index limit, the guaranteed gap in G_0+G_1 below 2h_alpha is
at least

    I_(alpha,B)=min{c_T B,
      inf_(x>=0) [log(1+(1-exp(-alpha x))/alpha)
                                      +c_T B exp(-2p x)]}. (CLG9)

This follows by x=log(1/d). Larger shift differences also satisfy
the stated lower bound after decreasing c_T.

For every fixed B, as alpha decreases to zero,

    I_(alpha,B) -> I_B
      =min{c_T B, inf_(x>=0)[log(1+x)+c_T B exp(-2p x)]}.    (CLG10)

To justify the infimum limit, note that for alpha x<=1,
(1-exp(-alpha x))/alpha>=c x, and for alpha x>=1 it is at least
c/alpha. A bounded minimizing value therefore confines x to one
compact set once alpha is sufficiently small; uniform convergence
there completes the argument.

The scalar bound has the precise asymptotic order

    I_B=log log B+O_T(1),                 B -> infinity.    (CLG11)

For the lower bound split at x=(log B)/(4p). Above that threshold,
log(1+x)>=log log B-C; below it, the exponential term is at least
c_T sqrt(B). For the upper bound choose
x=(log B+log log B)/(2p). This proves CLG11.

This is the asymptotic size of the explicit deterministic guarantee
CLG9, not a claim that an actual native solution attains that lower
bound. In particular it would be false to infer a gap proportional
to B merely because two O(alpha)-deficit inputs must be a fixed
distance apart. The log envelope can trade a larger normalized
deficit for a much smaller displacement.

## CLG4. What additive overlap does and does not give

The two constant-row kinetic laws, started in the fixed compact native
initial set, have a common positive phase-occupation component on any
fixed buffered time interval. This can be seen directly by splitting
off finitely many independent large continuous marks: two separated
mark times give an invertible map from the two marks to final position
and velocity. Additional fixed large marks, if needed, put both solved
marks away from zero. Restricting the remaining additive path to a
bounded event gives a common density on a compact receiving ball.
All choices depend only on the fixed driver, horizon and initial set.

Let theta>0 denote this common occupation mass. Since D_i>=0, CLG7
and the deterministic gap imply only

    theta I_B <= C_T(1+B^(sigma/2)).                        (CLG12)

As B increases, I_B/(1+B^(sigma/2)) tends to zero. Thus increasing
the envelope strength does not yield an asymptotic contradiction
from these estimates, despite having removed the entire variable
small-core mixing issue. No claim is made that every finite choice
of constants is impossible, or that this is a no-go theorem for all
logarithmic transforms. It identifies the exact price/gain pair of
this particular constant-row replacement.

An improvement would have to use the retained negative exponential
part or the native receiving residual to reduce CLG6's adverse
integral on the ACTUAL additive law. Paying it by its semiconvex
pointwise maximum gives the power loss above. The unrestricted
target remains unresolved.
