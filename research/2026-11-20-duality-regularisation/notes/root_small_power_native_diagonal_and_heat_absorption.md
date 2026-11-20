# A small-power native diagonal removes the complete incoming heat debit

Date: 20 November 2026. Author: `/root`.
Identifier: **SDH34**.
Status: finite capped heat absorption and explicit native fine/coarse
diagonal, subject to independent written audit. The actual residual
matrix history remains unabsorbed. This is not the target theorem.

The finite common-channel action is FCH34, exact
**1ca0462642aaafe0772c3341afc44a5672f9162f**; its tempered heat lower
bound is FCI34, exact **9e2ed469c5f29797b93a8f265f149d08d5ff6035**.
The global finite-classical pair barrier is GAP34, exact
**1d0b18639888913d2b5d41dc89ba2df8a4af8664**. The original zero-birth
native construction is ZBU32, exact
**13364903477669cc33c67f721b252a011b191c57**, together with its
ODP/ZDH own-height source law. These exact inputs were read completely.

The bounded-ratio heat comparison in Section 1 was found independently
by `/root/native_challenge` and checked directly by root. Its purpose
here is to check the otherwise nonstandard joint cap/power/native
limit in full; the old fixed-p cap-removal order is not being reused.

## 1. Full frozen-feature heat gain on a bounded common-carrier cone

Let a_i be the two observed populations of a common incoming measure
with features F(u_i)=u_i^(-p), 1<=u_i<=U. Then

    U^(-p)<=a_0/a_1<=U^p.

Write e=sqrt(a_0a_1), a_0=e exp(t), a_1=e exp(-t). Thus
|t|<=(p/2)log U. Let eta=1/(p+1), b_i=e^(1-eta)a_i^eta as in FCI,
and let P be ANY common probability channel preserving total mass.
Then

    H(Pb_0,Pb_1)-H(b_0,b_1)
       >=c_(p,U)[H(Pa_0,Pa_1)-H(a_0,a_1)],          (SDH1)
    c_(p,U)=eta^2 U^(-p^2/(p+1)).

For a proof, at each output with Pe>0 use the normalized incoming
measure with density proportional to e times the channel kernel.
For two independent draws t,t' from it put

    L_l^2=E exp(l t) E exp(-l t)
          =E cosh(l(t-t')).

The corresponding Hellinger output is (Pe)L_l. For 0<=eta<=1,

    cosh(eta x)-1
       >=eta^2 exp[-(1-eta)|x|](cosh x-1).

Indeed sinh(eta y)/sinh y>=eta exp[-(1-eta)y] for y>=0,
by concavity of 1-exp(-2eta y) in eta. Squaring gives the displayed
inequality. Since |t-t'|<=p log U,
L_eta^2-1>=c_(p,U)(L_1^2-1). Also L_eta<=L_1; division by
L_eta+1<=L_1+1 gives L_eta-1>=c_(p,U)(L_1-1). Integrate Pe and use
int Pe=int e to prove SDH1. This is a difference-of-gains estimate,
with no additive mass error at zero gain.

FCI therefore yields, for each common Gaussian physical mark,

    A_G(Q)>=k_(p,U) Heat_(c_-Q)(a),
    k_(p,U)=eta U^(-p^2/(p+1)),                     (SDH2)
    Heat_l(a)=H(P_l a_0,P_l a_1)-H(a_0,a_1)>=0.

The action is the genuine finite FCH action on the same pre-parent
and base observer. No infinitesimal Renyi-only replacement occurs.

## 2. Exact all-scale absorption of the incoming observation frame

In FCH's two-clock experiment, the incoming residual-mark debit at
original Q is EXACTLY Heat_(2bQ)(a): the incoming features are frozen,
and the observer heat matrix changes by bQ DD^T. This is the full
finite frame debit of HC/SP, before its former risk-log upper bound.

The residual clock rate is (1-c)nu_a(dQ), while the common Gaussian
branch rate is c nu_a(dQ), with
nu_a(dQ)=c_a Q^(-1-a)dQ and a=sigma/2. On each fixed physical
pre-parent/base-clock fibre, the positive change of variable
Q'=(2b/c_-)Q gives

    (1-c)int nu_a(dQ) Heat_(2bQ)(a)
      <=rho_(p,U,b) int nu_a(dQ') A_G(Q'),           (SDH3)
    rho_(p,U,b)=(1-c)(2b/c_-)^a/k_(p,U).

The source tests and incoming populations are independent of the
inserted mark size on this base fibre, exactly as in FCH12. The
rescaling is only in a nonnegative action comparison. The signed
original height generator is not rescaled.

Thus, whenever rho_(p,U,b)<c, FCH13 improves to

    [1-(gamma+p tau A_j)R] Coarse+Initial
       +c_F I_res+eta_p S_res+B_res+R_phys
       +(c-rho_(p,U,b)) A_G,total
      <=Fine+Terminal+(Delta_R/4)H_res,act+Exit.      (SDH4)

Every term refers to the same new FCH conditional experiment. The
entire frozen incoming heat history has disappeared. Its former
risk-log estimate is not also charged. A_G,total denotes the integral
of the complete finite B_G+C_G with nu_a before the coefficient c.
One may split the remaining positive coefficient into disjoint
allocations for later uses; one may not spend the removed part again.

For example k_(p,U)>=1/2 and

    2(1-c)(2b/c_-)^a<=c/2                           (SDH5)

leave at least c/2 of the Gaussian action. Take b smaller also than
the structural PMG residual Fisher/mirror restrictions for 0<p<=1.
These are fixed structural choices once k>=1/2 is ensured.

## 3. A valid simultaneous cap, power and native limit

Let alpha be the native sharp-family parameter, not a new assumed
regularity exponent. Fix tau>0, K>1 and 1/2<beta<1. For alpha small put

    L_alpha=log(1/alpha),
    M_alpha=alpha^(-K),
    p_alpha=L_alpha^(-beta),
    U_alpha=1+tau M_alpha.                           (SDH6)

Use the ACTUAL capped height rho_(M_alpha)(H)=M_alpha H/(M_alpha+H)
throughout the finite-classical FCH inequality. Then

    p_alpha log U_alpha -> infinity,
    p_alpha^2 log U_alpha ->0,
    k_(p_alpha,U_alpha)->1.                          (SDH7)

The first makes the opposite-height/cap floor vanish. The second
keeps the full-heat comparison uniformly nondegenerate. This is the
reason to vary p and the cap together; fixed-p removal of U would
destroy SDH2's coefficient.

No uncapped limiting height functional is asserted. Each finite
alpha has its own bounded cap and its own valid exponent. All
classical/localization limits are taken FIRST at that alpha and at
the positive fine scale chosen below. This is a legal numerical
diagonal of finite inequalities, provided the remaining matrix term
is controlled in the same diagonal.

## 4. The true fine face still vanishes on an explicit smaller scale

The old fixed-p logarithmic classifier cannot simply be reused when
p decreases to zero. Choose a fixed ell>0 and put

    delta_alpha=exp(-ell/alpha).

GAP's literal global finite-classical barrier gives, whenever the
current kinetic distance is at most delta_alpha,

    H_0(z_0)+H_1(z_1)
       >=[2exp(-c0 alpha)-1-exp(-ell)]_+/alpha
       >=c_ell/alpha                                (SDH8)

for sufficiently small alpha. Since K>1, the same sum of capped
heights is at least rho_(M_alpha)(c_ell/alpha)>=c_ell/(2alpha).
The exact posterior-pair bound therefore makes the fine overlap
of these close pairs at most

    C[1+tau c_ell/(2alpha)]^(-p_alpha/2)->0.           (SDH9)

This argument is uniform in the classical index because GAP retains
the complete exterior correction and all original receiving values.

For separated pairs, two histories producing the same Gaussian
output differ by their observation noises. At least one velocity
noise exceeds a fixed multiple of delta_alpha, or one position
noise exceeds a fixed multiple of delta_alpha^(1+sigma). Conditional
posterior Cauchy--Schwarz bounds their mass by a constant times the
square root of the corresponding raw noise probabilities.

For the residual stable-clock observer at age epsilon, these marginal
probabilities are bounded by

    C b^a epsilon delta_alpha^(-sigma),
    C b^a epsilon^(1+sigma)
                        delta_alpha^(-sigma(1+sigma)). (SDH10)

For example their characteristic exponents are respectively constant
multiples of b^a epsilon |xi|^sigma and
b^a epsilon^(1+sigma)|xi|^sigma, by the stable subordinator Laplace
formula. The usual split into jumps above the threshold and a
compensated second-moment bound below it proves these stable tail
bounds. A first moment of the full stable clock is not used.

Choose

    epsilon_alpha=exp(-L_f/alpha),   L_f>sigma ell.   (SDH11)

Both SDH10 probabilities then vanish exponentially in 1/alpha, and
so do their square roots. Together with SDH9 this proves that the
ACTUAL physical fine face at epsilon_alpha tends to zero. The full
clock is averaged only after the conditional Gaussian bound; raw
carrier masses are at most one. Future Q skeletons contain no
endpoint information and the observer noise is independent of them
conditionally as in FCH.

## 5. Own-height coarse mass, source and honest exits

The inherited zero-birth original law has, for each entrance cohort,

    E H_I(t,Z_t)<=A t+o_j(1)

up to its honest source stop, with the original full crossing marks.
Concavity of the cap and convexity of the feature give the lower
own-feature mass bound

    E F(1+tau rho_(M_alpha)(H_I))
       >=[1+tau(A t+o_j(1))]^(-p_alpha)->1.           (SDH12)

The original maximal moment bound supplies fixed phase cores of
positive cohort mass. The usual two separated future residual-clock
marks supply a common positive-definite Gaussian observation on a
fixed coarse age R. Their event is independent of the incoming
physical history and has a fixed positive structural probability
for each fixed b,R. Equal-covariance Gaussian affinity, followed by
concavity under mixing, therefore yields

    liminf_(alpha->0) liminf_j Coarse_R^psi
                            >=c_*(b,R,T)>0.          (SDH13)

This is the previous coarse certificate on the residual clock; its
intensity scale 1-c only changes structural constants. In the usual
short-time normalization its lower bound is of order
b^sigma R^(3+2sigma) with fixed own-height/core parameters. No
Gaussian density of the original phase law is assumed.

The physical source loss p_alpha tau A_j tends to zero after j tends
to infinity. The terminal face has the old bound R exp(-T/(4R));
R can be chosen small at fixed structural b so this is smaller than
a prescribed fraction of the positive coarse certificate. These
choices precede alpha. The initial age potential has favorable sign.

At each fixed alpha the cap factor in the true-exit estimate is
finite, although it grows as alpha decreases. Taking j first removes
the original source-box exits with that actual factor. Likewise all
finite-stage classical errors and clock stops are removed at fixed
alpha,p_alpha,M_alpha,epsilon_alpha. No bound uniform in j after an
unjustified exchange of these limits is being assumed.

## 6. What this actually closes

SDH3 closes the distinct frozen incoming heat obligation by the
retained common Gaussian finite action. SDH6--13 show that this
absorption is compatible with genuine native fine decay, positive
coarse mass, vanishing physical source factor, and honest exits.
They replace, rather than reuse, the old fixed-p cap-removal order.

The remaining right side of SDH4 is the ACTUAL residual matrix
history. Its sharp signed form, positive residual Fisher/source,
full entrance reserve and the unspent Gaussian action remain
available. Proving a strict comparison for that term is still
necessary before passing the whole diagonal or asserting a
contradiction. No such comparison is claimed in this note.
