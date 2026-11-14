# Logarithmic terminal weights: fine budget and a sharp ground-reaction test

Date: 2026-11-14 UTC. Author: /root/covariance_gate.
Abbreviation: **LGR**, version 1.
Status: positive auxiliary estimates and a scoped frozen-prior countertest;
independent audit requested. No native signed-current closure is claimed.

IRA replaces an upper reference-age face by a terminal-weight dilation
reaction. This note tests a slowly decaying terminal weight. It proves
that a constant native fine budget survives, despite the absence of any
positive polynomial reference-velocity moment. It also recovers the
qualitative SAME-field receiving replacement at each fixed fine range.
However the combined lower face and ground reaction do not generically
improve to a coefficient p-1: an explicit Cauchy example has coefficient p.

## 1. Weight, exact reference kernel, and mass

Keep IRA's original population, latent reference age, one observed F,
and fixed Gaussian width along every characteristic. Write

    W=V+y,   F=X+tau W+epsilon Z,
    z=log(tau_*/tau),
    K_tau(y)=int_tau^infinity p_A(y)dA/A.

Replace only the terminal velocity weight by

    k_(L,p)(w)=[L/(L+log<w>)]^p,
    L>0,  p>1,  <w>=(1+|w|^2)^(1/2).                  (LGR1)

The sender g is the native Student ground, and h is IRA's output weight.
All constants below may depend on the FIXED L,p. This is not a weight
dominated by g or by the product receiver eta.

The stable supremum bound proves, uniformly in v and A>=2,

    P_A k_(L,p)(v)
       <=C A^(-d/(2sigma))+C_(L,p)(1+log A)^(-p).       (LGR2)

Indeed split receiver space at |w|=A^(1/(2sigma)). The inner part is
at most ||p_A||_infinity times that ball's volume. On the outer part
the weight itself is at most C_(L,p)(1+log A)^(-p), while p_A has
mass one. This argument does not require a maximum-at-zero convolution
claim or a derivative of the parent law.

Because p>1, the large-age right side is integrable against dA/A.
For A<=2 use k<=1. Therefore

    int K_tau(y)k_(L,p)(v+y)dy <=C_(L,p) z              (LGR3)

uniformly over v and 0<tau<=H. The finite observation measure

    E_N Phi = z^(-1)E_(M_t,Z) int K_tau(y)
                 g(V)k_(L,p)(W)h(F)Phi(F,I)dy           (LGR4)

is thus dominated, after the auxiliary variables are integrated, by
C_(L,p)g(V)dM_t. The product-birth lower bound is unchanged: on its
fixed compact source/output/reference sets the new k has a positive
minimum.

## 2. A logarithmic displacement tail is enough for the fine budget

Fix 0<gamma<1. For small tau put R=tau^(gamma-1), so R tends to infinity.
Split the reference-age integral at A=R^sigma. On tau<=A<=R^sigma,

    P_A[k(W)1_(|W|>R)](v)<=k(R),

and the length in dA/A is at most C_gamma z. On A>=R^sigma apply
LGR2 and integrate its tail. The result is

    z^(-1) int K_tau(y)k(V+y)1_(tau|V+y|>tau^gamma)dy
          <=C_(gamma,L,p) z^(-p),                       (LGR5)

uniformly in V. The exponentially decreasing power contribution from
LGR2 is smaller. Enlarging the constant covers the remaining bounded
tau interval. An independent Gaussian with epsilon<=tau has a
super-polynomially small probability of exceeding a fixed multiple
of tau^gamma; its contribution is bounded using LGR3.

The native separated-level classifier uses only the observed F and
known actual time. LGR3 pays its bad-parent indicator on the unchanged
g-weighted original population. LGR5 pays its good-parent displacement
error. Since int_(z_0)^infinity z^(-p)dz is finite, the same horizon
change of variables and native layer cake give

    int_(z_0)^M int_(T_-)^(T_+) R(T,exp(-z))dT dz
          <=C_(L,p)+o_j(1),                             (LGR6)

for fixed finite M, epsilon<=exp(-M), and M<=c_f/alpha, in the original
order. No positive moment of W is used. Constants deteriorate as p
decreases to one; this statement is not uniform in p.

## 3. Fixed-floor native receiving replacement still holds

Let B be the SAME bounded NGB field, 0<=B<=1, and keep its original
sender estimates for |B-I|+A_gB. At a fixed finite fine range, let
tau>=tau_f>0. The total observation mass of |W|>R satisfies

    E_N 1_(|W|>R)
       <=C[R^(-d-sigma)+(L+log R)^(1-p)],    R>=4.       (LGR7)

To see this, split original senders at |V|=R/2. Large senders have
g(V)<=C R^(-d-sigma), and LGR3 pays their whole reference integral.
For |V|<=R/2 and |W|>R, the bound K_tau(W-V)<=C|W|^(-d) gives
the radial integral int_R^infinity k(r)dr/r. The finite original
population mass is included in C. This tail estimate is uniform in
tau and does not discard a physical receiver from the experiment.

On |W|<=R, K_tau<=C_(tau_f), and eta has a positive minimum on that
compact set. The actual completed product-channel receiving identity
therefore yields, after multiplication by the sender g and integration,

    int E_N |B(t,X,W)-I| dt dT
       <=C_(tau_f,R)d_j
           +C[R^(-d-sigma)+(L+log R)^(1-p)].             (LGR8)

Here h<=1 and z>=1 were only used as upper bounds. At each FIXED R,
the first term vanishes in the authorized native order. Then R may
increase. Equivalently, take the infimum of the displayed upper bounds
over fixed R: it is a genuine native-vanishing error at fixed tau_f.
This is weaker than IRA's linear receiving bound, but it is sufficient
for bounded-target replacements whose errors may depend on the fixed
fine range. It supplies no uniform risk clock.

The same replacement is valid in the ABSOLUTE ground-reaction measure.
For this it is useful that

    int K_tau(y)|y||grad k_(L,p)(v+y)|dy <=C_(L,p)        (LGR9)

uniformly in v,tau. Use K_tau(y)<=C|y|^(-d). In d=1, the resulting
convolution is bounded by ||grad k||_1, finite because k is decreasing
to zero. In d>=2 and |v|=R>=4, split receiver W into |W|<=R/2,
R/2<=|W|<=2R, and |W|>=2R. The first region costs at most
C R^(1-d) int_0^R r^(d-1)|k'(r)|dr<=C. The middle region uses
|grad k(W)|<=C/R and int_(|y|<=3R)|y|^(1-d)dy<=CR. The last region
costs int_(2R)^infinity dr/[r(L+log r)^(p+1)], finite uniformly.
Bounded v is immediate from the locally integrable |y|^(1-d) factor
and the same far integral. This also proves LGR9 for every p>0,
although the mass and fine results here use p>1.

On |V|<=R/2, |W|>R, the last tail is O((L+log R)^(-p)); on the
remaining large-sender region use LGR9 and g(V). Thus compact
truncation proves the analogue of LGR8 with |y||grad k(W)| replacing
k(W), with the stronger logarithmic tail (L+log R)^(-p). At a fixed
positive tau floor the extra factor 1/tau is harmless for a vanishing
native error. In particular I may be replaced by the SAME receiving
B inside the signed ground reaction. That replacement is not a sign
for its residual, and does not replace the fixed future chronology.

## 4. Exact current and the temptation to reduce its critical coefficient

The full IRA identity remains

    R'=J-S+R/(tau z)-(sigma+1)L_tau/(tau z)-D_k/tau.     (LGR10)

All physical receiving tails are retained. The new k has bounded
first and second logarithmic derivatives. LGR3 justifies integrated
physical small/large kernel bounds at each fixed floor, and LGR9
justifies the ground reaction. The output h also makes the explicit
copy transport derivative integrable: for |y|>1,
|y|K_tau(y)<=C, so after changing the mean of the Gaussian the
output-L1 integral is bounded by a fixed-floor constant times ||h||_1.
The inner |y| factor is integrable by K_tau<=C|y|^(-d). No moment of
the original X is needed for this legality statement.

The exact ground score is

    -y dot grad log k_(L,p)(W)
       =p [|W|^2-V dot W]
               /[<W>^2(L+log<W>)].                      (LGR11)

Its far-receiver factor decays logarithmically. However the SAME lower
face does not automatically improve its effective risk coefficient
from p to p-1. The following calculation tests that precise claim.

## 5. Cauchy two-point test of the combined lower face and reaction

This is a FROZEN-PRIOR calibration in d=1, sigma=1. It is not an actual
native source continuation. Use the normalized Cauchy reference

    p_A(y)=A/[pi(A^2+y^2)],
    K_tau(y)=arctan(|y|/tau)/(pi|y|).                     (LGR12)

A constant rescaling of reference age converts this convention to
IRA's chosen normalization and changes none of the logarithmic limits.
Take fair colors at (X,V)=(-1,0) and (1,0), and retain the actual
positive integrable output h. First set the Gaussian width to zero;
positive widths are restored below. The observed colored densities are

    p_i^tau(f)=g(0)h(f)/(2z tau)
         K_tau((f-x_i)/tau) k_(L,p)((f-x_i)/tau),
    x_0=-1, x_1=1.                                     (LGR13)

For f different from the two centers,

    (z^(p+1)/L^p) p_i^tau(f)
          ->a_i(f):=g(0)h(f)/(4|f-x_i|).                (LGR14)

Indeed K_tau(r/tau)/tau=arctan(|r|/tau^2)/(pi|r|),
and log<r/tau>=z+O_r(1). Since one of |f-x_i| is at least one,
the scaled minimum of the two densities is bounded by
C h(f)/(1+|f|), uniformly for small tau. The Bayes integrand is at
most that minimum. Dominated convergence gives the exact positive
finite limit

    (z^(p+1)/L^p) R_tau -> C_h,
    C_h=int g(0)h(f)/[4(|f+1|+|f-1|)]df >0.             (LGR15)

Let A_tau=-D_k/tau be the positive ground-reaction contribution in
this calibration, and write u_i=p_i/(p_0+p_1) for the color-i posterior.
Since V=0, its multiplier is

    p |W|^2/[tau<W>^2(L+log<W>)] .

On every fixed f away from the appropriate center, multiplying this
by tau z gives a limit p. This limit can be integrated against the
ACTUAL posterior losses. Here is a bound near the apparent exception.
For a fixed 0<a<1, remove |f-x_i|<tau^a from the contribution of color
i. Outside it, the multiplier times tau z is uniformly bounded.
Inside it, use p_i(1-u_i)^2<=p_(1-i) and the bound tau z times the
multiplier <=Cz. The opposite-color density there is at most
C z^(-p-1), and the interval has length 2tau^a. After scaling by
z^(p+1), the omitted integral is O(z tau^a), tending to zero.
Therefore

    tau z A_tau/R_tau ->p.                              (LGR16)

The SAME-posterior lower face is negligible at this scale. Its
color density divided by p_i^tau is

    z p_tau(W)/K_tau(W),
    p_tau(W)/K_tau(W)
       = tau |W|/[(tau^2+W^2)arctan(|W|/tau)]<=1.        (LGR17)

On |f-x_i|>=tau^a the ratio in LGR17 is at most Ctau^(2-a).
On the excluded interval use again the opposite-color density and
the length bound, with the extra factor z. Thus

    L_tau/R_tau ->0.                                    (LGR18)

Combining LGR16--18 proves

    [tau z/R_tau]
       [-D_k/tau - 2L_tau/(tau z)] ->p.                 (LGR19)

In particular no universal frozen-prior bound of this combined term
by c R/(tau z)+C R can hold with c<p and fixed finite C. The putative
coefficient p-1 fails this test. The explicit coefficient-one term
already present in LGR10 is separate; for this example the total
leading logarithmic risk exponent is p+1, consistently with LGR15.

For each fixed tau the densities, losses, reaction, and lower face are
continuous as a positive Gaussian width decreases to zero. Their
unweighted receiver measures are integrable by p>1 and LGR9, and
the densities converge smoothly on compact output sets and in L1.
One can therefore choose strictly positive epsilon_tau small enough
to preserve LGR15--19 along any sequence tau tending to zero. At each
such evaluation epsilon_tau is held FIXED when the physical/current
identity is differentiated; no artificial epsilon derivative is added.

## 6. Exact remaining native issue

LGR1--9 give a legitimate logarithmic terminal-weight variant with a
constant native fine budget and native-vanishing receiving substitutions
at every fixed finite range. LGR19 shows that slow weight decay and
the lower face alone do not provide the desired critical current.
The calibration does not have the actual common continuation, the
fixed future native reward, or its transport compatibility. It does
not refute IRA18 with those hypotheses or the original Holder target.

The next meaningful action is to use that compatibility in the signed
combined physical covariance and ground-reaction ledger, or to identify
another favorable term that offsets the coefficient exposed by LGR19.
An estimate based only on terminal-weight tail decay and the lower
reference-age face cannot make that inference.

Exact inputs:

- IRA v1, `7efbe8391d8029c7603886bca2c22c2c7f0bf4b5`:
  the exact observation/current identity, original source, and prefix.
- SVS v1, `9dce9829c633bccbe2fe62fb62fa0976eafd9fa4`:
  the exact stable upper density estimates used in LGR2.
- NGB v2, `2c07b3240b5265ba83bfe59e03f373e114d57ef8`:
  the SAME field and actual original-sender value/curvature work.
- JBP/LFB/STB at the versions bound by IRA: only the unchanged sharp
  native classifier, ordinary fidelity, and horizon layer cake.

All new logarithmic estimates and the Cauchy asymptotics are proved
above; no variable-coefficient heat-kernel theorem is imported.
