# A fixed Bayes-risk floor at a common selected physical time

Date: 2026-11-04. Author: /root/kinetic_regularization.
Status: auxiliary consequence of RSP; the RSP proof and this consequence
require independent reconstruction. Abbreviation: SRF.
The exact unrestricted Hölder target remains unresolved.

Frozen input: regularization_repeated_stopped_prefix_coupling.md,
Git blob 1be435e9c74916b3378e985133aae4434c2d5835. This note leaves that
audited candidate unchanged and makes its decoder consequence explicit.

## SRF1. Actual stopped laws and the observation

Take any two original kinetic laws covered by LCC/RSP, with their own
possibly different predictable even rows in the same stable interval and
a common bound on an initial beta moment. Their immutable tags are 0 and 1.
Complete their small marks exactly as in LCC; no original path is removed.

RSP constructs a coupling, a bounded stage-stopping index, and one final
COMMON log time theta in [0,N]. At the first successful candidate the two
candidate times agree; if no candidate succeeds, both are stopped at the
same final deterministic grid N. Thus the final theta is common even on
failure, although the intermediate failed candidate times need not agree.

Write Z^i_theta and Z^{r,i}_theta for the original and completed normalized
phases. On an event S of probability at least 1/2,

    Z^{r,0}_theta=Z^{r,1}_theta.                         (SRF1)

Each whole original marginal path law is unchanged. Every retained old
supermartingale to which the bounded stage optional-sampling argument
applies can be evaluated at theta. No claim is made that theta is a
stopping time for each original marginal's UNENLARGED physical filtration.

Let L:R^(2d)->R^m be a fixed linear map of norm at most L0. Examples are
the spatial projection, the full phase, and a fixed outgoing projection
xi+H eta. Given a>0, attach an independent standard Gaussian G in R^m and
define the observed tagged law by choosing an independent balanced tag I
and observing

    O=(theta, L Z^I_theta+aG).

The exact stopping time is included without observation noise. Define the
minimum classification error

    R_class(a)=inf_g P(g(O) != I),

over Borel g taking values in {0,1}. If pi(O)=P(I=1 | O), then

    R_class(a)=E min(pi,1-pi).

## SRF2. The completed laws have a common mass at the same time

Let P_i^r be the law of (theta,L Z^{r,i}_theta+aG). Couple the two Gaussian
marks identically on the full path coupling. By SRF1 the completed observed
outputs agree on S, including their exact time coordinate. Therefore, with
TV(P,Q)=sup_A|P(A)-Q(A)|,

    TV(P_0^r,P_1^r)<=P(S^c)<=1/2.                      (SRF2)

Equivalently their overlap mass is at least 1/2. This is a joint time-data
statement, not a comparison after deleting the time variable.

## SRF3. Actual completion error pays observation distance

For equal-covariance Gaussians,

    TV(N(y,a^2 I),N(y',a^2 I))
        <=min(1,C_m |y-y'|/a).

For example integrate the directional derivative of the translated
Gaussian density along the segment from y to y'. Its L1 derivative norm
is C_m/a. This proves the bound directly, with the conventional factor
1/2 absorbed into C_m.

Couple each original and completed output using its actual same-time path
pair and retain theta exactly. Disintegrate only to apply the Gaussian
translation bound, then integrate. Convexity of total variation gives

    TV(P_i,P_i^r)
      <=C_m L0 a^(-1) E|Z^i_theta-Z^{r,i}_theta|
      <=C a^(-1) e_r(N),                              (SRF3)

where RSP's continuous-time maximum estimate is

    e_r(N)=r^(1-sigma/2)sqrt(log(N+2))+r log(N+2).

No centering of the completion error at theta is assumed. The maximum
estimate is precisely what makes its optional selection admissible.

Combining SRF2--3 yields

    TV(P_0,P_1)<=1/2+2C e_r(N)/a,

hence the binary testing identity gives

    R_class(a)=(1-TV(P_0,P_1))/2
                   >=1/4-C e_r(N)/a.                 (SRF4)

In particular, after enlarging a structural constant,

    a>=8C e_r(N)  implies  R_class(a)>=1/8.           (SRF5)

The posterior variance also obeys

    E[pi(1-pi)]>=R_class(a)/2>=1/16,

because p(1-p)>=min(p,1-p)/2. Its expected absolute binary posterior loss
is 2E[pi(1-pi)] and is therefore at least 1/8. These definitions distinguish
classification error, posterior variance and absolute posterior loss.

## SRF4. An explicit resolution-versus-horizon bound at every order

Put

    kappa=(2-sigma)/2>0,       P=sigma+2sigma^2.

RSP permits N<=C r^(-P). For small r,

    e_r(N)<=C r^kappa sqrt(log(e/r)),

since r log(e/r) is absorbed by this expression. For every sufficiently
small prescribed observation width a, choose

    r=c a^(1/kappa) [log(e/a)]^(-1/(2kappa)),

with structural c>0 sufficiently small. Then SRF5 holds, while

    N <= C a^(-P/kappa) [log(e/a)]^(P/(2kappa)).         (SRF6)

Equivalently,

    P/kappa=2sigma(1+2sigma)/(2-sigma).

The physical horizon is exp(N)-1. Thus a fixed positive risk floor at
arbitrarily fine NORMALIZED observation resolution is available, at the
cost of an exponential physical horizon whose logarithm has the explicit
polynomial bound SRF6. Constants depend on d,sigma,lambda,Lambda, the
initial beta-moment bound, beta, and L0.

This is an all-order statement for every fixed 0<sigma<2. The deterioration
as sigma approaches two is explicit through kappa; no uniformity in that
limit is asserted. If lambda=Lambda the actual completion is zero and the
argument is stronger, but the displayed upper bounds remain valid.

## SRF5. Exact value and limitation for the sharp-profile problem

The result excludes a family of increasingly fine, uniformly faithful
COMMON observations on this selected actual stopping experiment. It applies
even if the two tagwise rows differ, and it keeps the exact shared time.
It does not require either unsmoothed marginal to have a Lebesgue density.

For the original sharp-profile route, the necessary complementary upper
bound would have to control this SAME stopped observation law. A posterior
selected at a fixed deterministic terminal time is a different object.
The stage coupling preserves old raw-profile supermartingales, but it does
not automatically turn their raw fidelity into fidelity after a Gaussian
spatial or phase observation.

The successful completed velocity may have size O(1/h), and the chosen
physical horizon may be exp(C a^(-P/kappa) log(e/a)^(P/(2kappa))). These
features must be retained in any source, exit, envelope, or decoder estimate.
The existing raw exponent-alpha modulus and ancient-horizon envelope do
not pay that horizon. SRF is therefore a rigorous conditional consequence
of the RSP coupling, not a resolution of the Hölder target.
