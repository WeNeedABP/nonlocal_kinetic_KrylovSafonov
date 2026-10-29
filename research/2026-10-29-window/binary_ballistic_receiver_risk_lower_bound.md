# Original-law ballistic receiver persistence and a polynomial risk floor

Date: 2026-10-29. Author: `/root/binary_current`.

**Status:** new actual-law quantitative lemma and its first-source
consequence; reconstructed by the author, independent review requested.
The result supplies a positive-age region of overlap. Its scale is
compatible with the existing logarithmic upper risk bound and does
not resolve the target.

Unlike the finite-moment hierarchy in MSP, every estimate here uses
the FULL original stable compensator. No jump channel is suppressed,
no survival likelihood is applied, and no common Markov transition
kernel is assumed.

## BRP1. A uniform ballistic coupling estimate

Let X_a=X_0+integral_0^a V_r dr be an actual conservative law with
zero symmetric velocity drift and even predictable compensator

    k_a(w)|w|^(-d-sigma)dw da,
    lambda<=k_a(w)<=Lambda,  k_a(w)=k_a(-w).

The coefficient may retain the entire past and an immutable binary
tag I. For every 0<beta<min(1,sigma), the stable characteristic bounds
imply, uniformly conditionally on the initial past,

    P(sup_(0<=r<=a)|V_r-V_0|>z)
                              <=min(1,C a z^(-sigma)),
    E sup_(0<=r<=a)|V_r-V_0|^beta<=C_beta a^(beta/sigma).
                                                               (BRP1.1)

To see the tail estimate, split increments at size comparable to z.
The probability of a larger jump is at most C a z^(-sigma).
The remaining compensated martingale has quadratic-variation rate
at most C z^(2-sigma), so the L2 maximal inequality gives the same
bound. Evenness makes the annular drift zero for either truncation
convention. Integrating the tail gives the second estimate.

Consequently, for the same-path ballistic approximation

    Y_a=X_0+aV_0,
    E_a=X_a-Y_a=integral_0^a(V_r-V_0)dr,

one has

    E|E_a|^beta<=C a^(beta(1+1/sigma)).              (BRP1.2)

No second moment of the original stable velocity is used.

For a random position Z define its Gaussian spatial binary risk by

    D(Z;epsilon)=E Var(I|Z+epsilon G),

where G is an independent standard Gaussian. If Z and Z' are
coupled with the SAME I, their two tagged observation densities
satisfy

    sum_i ||p_i-p_i'||_(L1)
        <=E||gamma_epsilon(.-Z)-gamma_epsilon(.-Z')||_(L1)
        <=C E min(1,|Z-Z'|/epsilon).

The risk density H(p_0,p_1)=p_0p_1/(p_0+p_1) has both partial
derivatives in [0,1]. Hence H is Lipschitz in the sum norm and

    |D(X_a;epsilon)-D(X_0+aV_0;epsilon)|
          <=C_beta (a^(1+1/sigma)/epsilon)^beta.     (BRP1.3)

The bound can always be capped by an absolute constant. It applies
to every original first-receiver cohort after disintegration because
the same characteristic bounds hold for its unchanged future law.

## BRP2. Uniform ballistic overlap from a wide fresh receiver

Let the normalized birth law be

    mu(dx,dI) tensor r_ell(v)dv,
    r_ell(v)=ell^(-d)r_1(v/ell),
    r_1(v)=c_d exp(-sqrt(1+|v|^2)).                 (BRP2.1)

Assume both tag masses are at least p_0>0 and
integral |x|^beta mu(dx,dI)<=M. For ages with

    1<=a ell<=2,

the ballistic tagged spatial laws are

    mu_i * r_(a ell).

There is a constant c_0=c_0(d,p_0,M,beta,r_1)>0 such that, uniformly
over these mu, all such ages, and 0<epsilon<=1,

    D(X_0+aV_0;epsilon)>=c_0.                       (BRP2.2)

Proof. Choose a fixed ball B_L containing at least p_0/2 mass of
each mu_i, using the beta moment. The densities r_l are uniformly
positive on every fixed compact set for 1<=l<=2. Thus both
mu_i*r_l are bounded below by a positive structural constant on
B_2. After convolution with gamma_epsilon, epsilon<=1, they are
still bounded below on B_1: restrict the Gaussian displacement to
B_1. Since H(a,b)>=min(a,b)/2, integrating over B_1 proves the
claim. Neither a density nor a regular boundary for mu_i is assumed.

Choose a fixed K sufficiently large depending on the constants
above and the stable increment bound, and set

    epsilon_ell=K ell^(-(1+1/sigma)).                 (BRP2.3)

For all sufficiently large ell, epsilon_ell<=1 and (BRP1.3) is
at most c_0/2 throughout 1/ell<=a<=2/ell. Therefore the ACTUAL
original-law descendants satisfy

    D(X_a;epsilon_ell)>=c_0/2,
    1/ell<=a<=2/ell.                                (BRP2.4)

This is a genuine positive-age persistence statement. Its blur is
comparable, with a large fixed factor, to the maximal stable spatial
error over that short age interval. It is not a zero-blur statement
at a fixed positive age.

## BRP3. The wide receiver is a literal original finite source

Return to one original sharp-family law, or its OLU limit, on
[0,T]. Assume both immutable tag masses are at least p_*>0 and

    sup_(0<=t<=T) E(|X_t|^beta+|V_t|^beta)<=M_*.

Choose R_0 so that P(|V_t|>R_0)<=p_*/4 uniformly in t, and a
smooth chi_R equal to one on B_(R_0) and zero outside B_(2R_0).
For ell>=max(1,2R_0),

    sup_(|v|<=2R_0,v') r_ell(v')|v'-v|^(d+sigma)
       <=C_r ell^sigma,

because r_1 has an exponential tail. Thus, for one fixed small
c_r>0,

    J_(ell,z)(dv')=q_ell chi_R(v)r_ell(v')dv',
    q_ell=c_r lambda ell^(-sigma),                  (BRP3.1)

is a subkernel of the original jump compensator. Mark this channel,
record only its FIRST selected receiver, and continue its descendants
under the full original dynamics. For sufficiently large ell,
q_ell T<=p_*/4.

At birth time s its exact tagged source is

    rho_(s,ell)(dx,dI,dv')
      =q_ell E[1_(N_(s-)=0)chi_R(V_s)delta_(X_s,I)]
                                                r_ell(v')dv'. (BRP3.2)

Each tag has source mass at least q_ell p_*/2, and the total
source mass r_(s,ell) lies in [q_ell p_*,q_ell]. The normalized
source therefore has both tag probabilities at least p_*/2.
Its spatial beta moment is at most M_*/p_*.
All constants in BRP2 are consequently uniform in s and ell.

This marking does not remove a jump or modify the original drift.
In particular it is harmless that (BRP3.1) is generally not even
in the increment measured from v. No residual law for K-J is used.

## BRP4. A polynomial lower bound for original spatial noisy risk

Fix S>0 and A>0 with S+A<=T. Take ell large enough that 2/ell<=A.
Let D_(s,ell)(a,epsilon) be the normalized cohort risk at age a.
By BRP2--3,

    integral_0^S r_(s,ell) ds
        integral_(1/ell)^(2/ell) D_(s,ell)(a,epsilon_ell)da
                         >=c S q_ell/ell
                         >=c' ell^(-(sigma+1)).      (BRP4.1)

Here and below constants absorb the fixed positive tag proportions.
To compare with the original law, use its own Gaussian-observation
Bayes estimator g_t(x)=E[I|X_t+epsilon_ell G=x]. On each cohort
it is merely a candidate estimator, so cohort optimality gives
an upper bound by its conditional squared loss. Exact Campbell
bookkeeping turns that loss integral into

    E integral_0^T 1_(tau<=S)
       1_(1/ell<=t-tau<=2/ell)
       (I-g_t(X_t+epsilon_ell G))^2 dt.

There is at most one recorded birth per path. Dropping the two
indicators only increases this nonnegative integral. Therefore

    integral_0^T E Var(I|X_t+epsilon_ell G)dt
                         >=c' ell^(-(sigma+1)).      (BRP4.2)

No inequality comparing posteriors before and after conditioning on
a source event is used. The argument compares each posterior only
with one explicit candidate estimator under its own law.

Since epsilon_ell^sigma=K^sigma ell^(-(sigma+1)), (BRP4.2) is
equivalent to the uniform small-noise floor

    integral_0^T E Var(I|X_t+epsilon G)dt
                              >=c_* epsilon^sigma,
    0<epsilon<=epsilon_*.                           (BRP4.3)

Every sufficiently small epsilon occurs by taking the real parameter
ell=(K/epsilon)^(sigma/(sigma+1)); a discrete subsequence is not
necessary. Constants depend on the fixed stable bounds, T,S,A,
p_*,M_*,beta and the chosen receiving profile, not on a sharp-family
index alpha or on any regularity of the coefficient.

The same result is valid for a past-dependent coefficient that does
not come from a common state function. It is thus a genuine actual-
law smoothing estimate, but its exponent alone cannot exploit the
full common-state sharp-profile structure.

## BRP5. Comparison with the existing spatial tag limit

OLU proves the original sharp-family upper bound

    (1/T)integral_0^T E Var(I|X_t+exp(-s)G)dt
                  <=C[ell_log(s)/s]^theta_0,

where ell_log(s)=1+log(2+s)/log(e+log(2+s)) and alpha s<=1+sigma.
The new floor (BRP4.3) is of order exp(-sigma s). These bounds are
compatible. In particular BRP4.3 does not exclude a readable limit
I=chi(t,X_t): its positive-noise risk can tend to zero between these
two rates.

The calculation precisely locates the loss in a wide, fast receiver
argument. A receiving velocity of scale ell has source rate of order
ell^(-sigma), and its useful ballistic age interval has width of
order ell^(-1). Their product is ell^(-(sigma+1)). Removing either
factor would require a new estimate: a fixed-age selected-time
trace is not supplied by occupation risk, and a rare source cannot
be normalized for free.

A directly supported conditional criterion is that an actual law
with the stated nontrivial tags and moments cannot have its
time-integrated Gaussian spatial risk bounded by O(epsilon^eta)
for any eta>sigma. No such stronger upper estimate has been proved
for the present sharp family. The exact target remains unresolved.

## Exact dependencies

- FSR, `binary_first_source_sharp_age_rate.md`, blob
  `6fb7eaad472123708ea8e09d8c73de2dd1147381`: first-source
  disintegration and unchanged future law.
- OLU, `binary_original_law_spatial_tag_upgrade.md`, blob
  `dff516979027fa63cb85d0d789f7e5fd17514f06`: the actual original
  compactness law and the spatial risk rate used only in BRP5.
- CBR, `binary_curvature_budget_and_fresh_receiver.md`, blob
  `5dd3b3572b229db29b7b87e036d95964a0d24507`: fresh receiving
  subkernel interface, here instantiated with an exponential tail.

BRP1's maximal estimate is also reconstructed above directly from
the same stable characteristics retained in MRP/OLU. No external
regularity or uniqueness result is imported.
