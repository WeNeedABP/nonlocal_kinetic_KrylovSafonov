# Testing fixed-count bridges against moment closure: the scale and count costs

Date: 2026-11-13 UTC. Author: /root/current_bound.
Abbreviation: **BMT**, version 2.
Revision: the leg moment statement is restricted to the endpoint and
time-integrated bounds actually used; no additional path-maximal theorem
is invoked.
Status: same-law auxiliary moment test and a scoped failure of the
available quantitative bounds. No signed common-flux estimate is proved.

This records one concrete combination of FBR and RMP, rather than treating
many broad resets as automatically smoothing the original spatial law.
It gives an ordinary-bridge moment comparison at resolvable spatial
scales, then shows why the known linear-native comparison constants do
not close a logarithmic fine-budget argument on those scales.

## 1. Exact last-broad-reset chronology

Use FBR v4, fb706172f8e690db0cceef2cbcd6800dd7ba76ef, on elapsed prefix
[0,H0], with bridge endpoint T_b>H0 and exactly n broad product resets.
The broad receiver is eta_R(v)=R^(-D)eta(v/R), R>=1, and the original
rate is a_R=c R^(-beta), beta=D+2sigma. The old genuine source stays
reserved disjointly. All other natural jumps remain in the residual.

Conditional on the total count n, the broad times are the ordered n
independent uniform points in [0,T_b]. This is a statement about the
external marked clock, not independence of the physical state from its
past reset times. Let A_c be the time since the last broad reset, taking
A_c=c if none has occurred. For 0<=u<c,

  P(A_c>u)=(1-u/T_b)^n,
  E A_c<=T_b/(n+1).                               (BMT1)

Also P(no broad reset before c)=(1-c/T_b)^n. Conditional on all broad
clock times, between broad events the physical law is exactly the old
natural residual with the rate-a_R eta_R mechanism removed. At every
broad event its receiving velocity is a fresh eta_R variable independent
of the complete incoming record. Conditioning later broad times does
not alter that receiver or the intervening residual law.

## 2. Normalized moment bounds on each actual last-reset leg

Choose fixed p>3 with p<D+2sigma, using NML's fixed dimension lift if
needed. On a leg starting from eta_R, the residual has uniformly bounded
normalized endpoint and time-integrated moments

  sup_(0<=u<=H0) E|V_u/R|^p<=C_p,
  E int_0^u |V_l/R|^p dl<=C_p u.                  (BMT2)

These bounds are uniform in R and the spatial start. One may
prove this by polynomial localization and the full natural moment
bounds. The natural generator obeys L_Q< v >^p<=C_p-c_p< v >^p, as in
NDP. Removing the broad finite reset changes that drift by
-a_R[E_eta_R< V >^p-< v >^p], whose upper bound is a_R< v >^p. With the
fixed marking constant c chosen small relative to c_p, this preserves
an upper linear Lyapunov bound independent of R. Localization, Fatou,
and Gronwall, using the initial eta_R p moment C_p R^p, give BMT2.
Only these endpoint and time-integrated bounds are needed below;
no additional path-supremum estimate is asserted here.

Test the three normalized velocity functions
1, v_j/R, v_jv_k/R^2 against H*k_rho(x), |H|<=1, with the same spatial-only
Student copy as RMP. The residual collision terms have magnitude at most
C(1+|v/R|^2). The transport term costs at most

  C(R/rho)(1+|v/R|^3).

Consequently the one-leg expected change, in the moment-valued spatial
TV norm, is at most C u(1+R/rho). Comparing its birth spatial position
with the current one uses E int|V|<=CRu and has the same bound. At a true
broad birth the normalized moments are exactly 1, zero, and C_eta.
The calculation is uniform in the actual incoming spatial/color record;
therefore it remains valid after integrating the last-reset clock and
the observed original birth S. It uses the full residual law, not a
free-flight substitute.

On the no-broad-reset branch the initial receiver is eta rather than
eta_R. Its normalized moments are bounded uniformly, but its normalized
covariance need not equal C_eta. This branch is retained with its exact
probability; it is not relabeled as a broad product birth.

## 3. Ordinary bridge moments after spatial copying

Let m_c be the spatial marginal of the ACTUAL ordinary bridge law,
aggregating the finite count state if desired. Retain S and the bit.
Let N_i,J_i,P_i be its spatially copied mass, velocity, and second-moment
densities at radius rho. Thus N_i=m_(c,i)*k_rho exactly. For any fixed
positive c0<=c<=H0, the preceding leg calculation and BMT1 give

  ||J_i/R||_1
   +||P_i/R^2-C_eta N_i||_1
    <=C[(1+R/rho)T_b/(n+1)+(1-c0/T_b)^n].          (BMT3)

Norms integrate the original birth coordinate and spatial output. The
same statement can be made count-fiberwise before summing, with its
actual age distribution. BMT3 is an ordinary-parent statement for this
SPECIFIC bridge, unlike RMP's pure-recent population comparison.

Put delta_(n,R,rho) equal to the bracketed right side, and suppose it is
at most one. The copied normalized velocity has a uniform p moment.
Exactly the RMP interpolation gives

  int N |b/R|^2<=C delta^theta,
  int N ||Sigma/R^2-C_eta||<=C delta^theta,
  theta=(p-2)/(p-1).                               (BMT4)

Thus a fixed fraction of R^2 C_eta is a covariance lower bound outside
an N-mass O(delta^theta) set. There is still no estimate for the inverse
covariance on the exceptional set and no uncopied covariance estimate.

With R^2=n/T_b, the resolved-scale error in BMT3 is

  C[1/(R rho)+1/R^2+exp(-c n)].                    (BMT5)

This is the expected velocity-refresh diffusion scaling. It is only a
moment comparison after a spatial copy. It does not imply total-variation
convergence of the unsmoothed colored spatial laws, nor does it make the
remaining common transport current small or give it a sign.

## 4. Why these bounds alone do not close the native fine budget

The bridge event probability is EXACTLY

  p_(n,R)=exp(-a_R T_b)(a_R T_b)^n/n!.

For fixed n,R the native decoder error and integrated logarithmic fine
budget remain valid with finite constants; FBR retains the factor
p_(n,R)^(-1). Under R^2=n/T_b, the elementary lower Stirling bound
n!>=(n/e)^n gives, for large R,

  log(1/p_(n,R))
    >=n[log(n/(a_R T_b))-1]
    >=c R^2 log R.                                (BMT6)

To make BMT5 small at the finest spatial scale, one must keep
R rho_min tending to infinity. Thus the available logarithmic length
Z=log(1/rho_min) is at most O(log R). For any nonnegative GAC clock,
G>=1 and its reciprocal denominator H(Z)=int dz/G(z) is at most Z.
The KNOWN fine-budget upper bound furnished by bounded conditioning is
C/p_(n,R); inserting that bound into GAC therefore does not produce a
vanishing C/[p_(n,R)H(Z)]. Making the original alpha smaller does not
remove this mismatch, because the classifier proof divides the native
error by the original sharp exponent alpha.

This is a failure of the stated comparison estimates to close this
particular diagonal. It is NOT a lower bound of order 1/p on the actual
fine budget, and does not rule out a sharper conditional calibration,
a signed estimate avoiding a moment-approximation floor, or a genuinely
fixed-parameter communication theorem. For fixed n,R, letting alpha go
to zero leaves an alpha-independent resolution floor in BMT5; simply
calling those parameters structural does not erase it.

The ordinary-parent flux/source distinction, all full receiving marks,
and the dependence on the prescribed bridge event remain explicit.
No conclusion about the unrestricted Holder target is obtained.

Exact inputs: FBR v4 fb706172f8e690db0cceef2cbcd6800dd7ba76ef,
independent audit 72fa85eae928c724c29ae8af2b0d57faeb6ca7c1;
RMP b5a7e59c1b45c1d6a4823c1963eb80493646a8b4;
NML v2 4e3c82f3e99140dcb5623cce6f500514d923e758;
NDP v1 58b6c550cdbce48c05f300f89e9c978ccefb2af8.
