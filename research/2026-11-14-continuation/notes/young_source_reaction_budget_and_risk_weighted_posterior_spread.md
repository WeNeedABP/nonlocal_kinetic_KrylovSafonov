# Young-source reaction and the same risk-weighted posterior

Date: 2026-11-14 UTC. Author: /root/repo_setup.
Abbreviation: **YRS**, version 1.
Status: positive source-age interface, with no signed transport closure.

KLP-C gives joint reference/physical velocity spread for old source
cohorts. This note places that statement on IRA's unchanged complete
population and on the measure actually weighted by its squared Bayes
loss. It also bounds the young-cohort part of the terminal reaction.
The split is only an algebraic split of that reaction; the population,
observation, posterior, and current are never replaced.

## 1. Original source and exact reference experiment

Let the original immutable-color population be

    M_t=int_(s<=t) B(ds,dz,di) P^q_(s,t)(z,dz'),
    B_* = int B(ds,dz,di) < infinity.                 (YRS1)

Here B is the genuine first-product source, its true birth time S is
retained as a latent variable, and the conservative original law and
its smooth native-stage construction are exactly those of IRA/KLP.
An already specified mass-decreasing true exit convention only improves
the mass estimate below. No postbirth event is selected. The finite
source mass B_* is structural in the native experiment. The proof does
not require a pointwise bound for its density in birth time.

Use IRA with a=A_0 tau, zeta=log(tau_*/tau)>0, true latent reference
age b in [a,infinity), and

    Y ~ p_b,  W=V+Y,  F=X+tau W+epsilon Z,
    dN=zeta^(-1) g(V) k(W) h(F)
                       dM_(T-tau) p_b(Y)dY db/b dgamma(Z). (YRS2)

The original positive terminal weight is k(w)=exp(-<w>^beta),
0<beta<1; g(v)=<v>^(-d-sigma), and 0<h<=1 is IRA's output weight.
The Gaussian floor epsilon>=0 is unchanged. Let u(F)=E_N[I|F] be
the posterior of the ENTIRE experiment, r_I=I-u(F), and

    D_k=E_N[(W-V).grad log k(W) r_I^2].                (YRS3)

Fix 0<tau<=H<=1 in the fine range. Put

    m_b=min(b^(1/sigma),1),
    ell_b=tau m_b,  h_b=ell_b^(sigma/(sigma+1)),
    rho_b=ell_b^(1/(sigma+1)),  c_sigma=sigma/(sigma+1).
                                                            (YRS4)

Call the contribution young when T-tau-S<h_b, and old otherwise.
These indicators split only the integrand of YRS3. Denote the resulting
terms D_(k,young) and D_(k,old). In particular, u is not refitted on
either piece. No derivative of the age indicator is taken, so there
is no artificial source face hidden in the calculation.

## 2. A full-tail reaction bound independent of reference age

For every a>0 and v,

    int K_a(y) |y| |grad k(v+y)|dy <= C.               (YRS5)

Indeed the exact stable density bounds give K_a(y)<=C|y|^(-d) for
y!=0, uniformly in a. On |y|<=1 use boundedness of grad k and the
integrability of |y|^(1-d). On |y|>1 use |y|^(1-d)<=1 and
||grad k||_1<infinity. This proof includes every reference age and
the complete reference tail. It neither assumes an unweighted first
velocity moment nor takes a separate divergent outgoing rate.

Since h_b<=tau^c_sigma, g,h,r_I^2<=1, and the Gaussian has mass one,
YRS5 yields

    |D_(k,young)(T,tau)|
       <=C zeta^(-1) M_(T-tau){T-tau-S<tau^c_sigma}.  (YRS6)

The true source chronology gives the elementary integrated estimate

    int_R M_t{t-S<d} dt <= d B_*,   d>0.              (YRS7)

To prove it, use YRS1 and Tonelli. Each birth contributes a descendant
of mass at most one for a time interval of length d. This also covers
atoms in birth time and arbitrary positive dependence of the spatial
source on its retained color and history.

Consequently, for every finite fine prefix and every T integration
set, enlargement to all physical t=T-tau gives

    int_T int_(tau_f)^delta
          zeta |D_(k,young)(T,tau)| dtau/tau
       <= (C B_*/c_sigma) delta^c_sigma,
       0<tau_f<delta<=H.                              (YRS8)

The same bound holds with an additional nonnegative clock bounded by
a structural constant, in particular RKR's exp(-C tau). It is uniform
in the fine cutoff, the native stage, and the Gaussian floor. It tends
to zero as the UPPER fine horizon delta tends to zero.

A merely bounded full-prefix cost need not be harmless: it could
consume the fixed coarse/source risk floor in a critical-clock proof.
YRS8 supplies a small-tail statement, not permission to delete an
arbitrary coarse reaction interval. It does not prove RKR10.

## 3. Covariance on the actual squared-loss measure

Fix T,tau,f,b and a Gaussian latent value. Disintegrate the original
population by its true first birth, retaining only old cohorts and,
if desired, one immutable color. Every retained cohort has physical
age at least h_b. KLP-C's KC6 therefore applies with the SAME actual
single-age likelihood and gives

    Cov((W,V)|f,b,Z,old,I=i)
        >=c diag(m_b^2 Id,rho_b^2 Id).                 (YRS9)

Mixture over older birth times and initial source phases preserves this
bound by total covariance. The source-age restriction is measurable
before the physical evolution of each cohort; it is not a future
survival condition. KLP's stated native smooth-law construction scope
is retained.

Now multiply each color component by its full-experiment loss
(i-u(f))^2. At fixed f this is a nonnegative CONSTANT on that color
component. Therefore it only changes the positive mixture weights,
and cannot invalidate YRS9. If the old loss mass is positive, its
normalized joint posterior satisfies the same matrix inequality.
Its moments are finite by KC2, since it is a positive submeasure of
IRA's actual loss-weighted posterior.

After mixing b and the Gaussian latent, this gives the precise form

    Cov_(old,r^2)((W,V)|F=f)
       >=c diag(E_(old,r^2)[m_B^2|f] Id,
                         E_(old,r^2)[rho_B^2|f] Id).   (YRS10)

The expectations in this display use the OLD squared-loss measure,
not the unweighted posterior reference-age distribution. Replacing
them by the latter would be unjustified. Equivalently, for every
vector a,beta and every chosen center c,

    int_old r_I^2 |a.W+beta.V-c|^2 dN(.|F=f)
       >=c_0 int_old r_I^2
                     [m_B^2|a|^2+rho_B^2|beta|^2]dN(.|F=f). (YRS11)

This unnormalized formulation does not divide by a small old risk.
For Y=W-V it gives the lower form with m_B^2+rho_B^2. The conditional
slab and fractional inverse-pair bounds from KLP may likewise be
mixed only with their own actual old loss/age weights.

For comparison, when there is no age restriction and p_i(f)>0, the
normalized squared-loss posterior is exactly

    pi_f^(r^2)=u(f) pi_(0,f)+(1-u(f)) pi_(1,f).        (YRS12)

This follows from p_0=p(1-u), p_1=pu and R(f)=p u(1-u).
It is not the ordinary posterior, and the color weights are reversed.
Both color laws nevertheless inherit the same KLP inequalities, which
is why this risk weighting is legal without a new physical population.

## 4. The actual first-birth windows remove young cohorts exactly

This is the actual saved native geometry, not an extra age hypothesis.
JBP1 fixes the genuine first-source strip [a,b] and
M_t=int_a^min(t,b) B_s^orig P^orig_(s,t)ds. The immediately following
definition fixes T in [T_-,T_+] with b<T_-. SBO1 and IRA retain those
same windows. Set b_*=b and Delta=T_--b>0. Thus every original first
birth precedes b_* and every allowed T satisfies T>=b_*+Delta. Define

    delta_0=min(1,Delta/2,(Delta/2)^((sigma+1)/sigma)). (YRS13)

For 0<tau<=delta_0, every contributing cohort has

    T-tau-S>=Delta-tau>=Delta/2>=tau^c_sigma>=h_B.

Thus the young part is identically zero throughout this entire fine
strip. YRS10--11 then hold for the COMPLETE IRA squared-loss posterior
with no age error and with the actual posterior age expectations.
Birth time remains hidden in the observation: disintegration was only
a proof device for a uniform inequality. This is the native buffered
use of KLP-C, rather than an assertion of X/W spread at literal birth.

## 5. What still needs to be proved

YRS9--13 put a finite, nondegenerate joint covariance on the precise
loss measure appearing in the terminal reaction, and YRS8 controls
the genuinely young fine tail when sources continue. They do not
give a favorable sign for YRS3. A covariance lower bound does not
bound a signed source transport action or remove the RTC parent versus
receiver term. A successful use must still derive that signed estimate
from the same field and native chronology, retaining all source and
endpoint terms. The exact Hölder target remains unresolved.

Exact dependencies: KLP v1 8f75ec6f2ea33f0a9a7d869ed6f05f0b894397da;
KLP-C v1 a7a566c80d48cfb935fe9569a5088f5bc1c23a1c;
IRA v1 7efbe8391d8029c7603886bca2c22c2c7f0bf4b5;
RKR v1 bab46f6afa2c623590d1bcb012530cd2bbad71a4;
JBP v1 8435117a14ed78899841d99957ccb64c3d01d5e1, Section 1
(original source and future windows, reread in full for this use);
SBO v1 788fb00422363ef647e102acf5cb263df3f57cf8, Section 1.

Provenance: KLP/KLP-C are /root's results. This note derives the true
young-source integral, the exact same-posterior loss weighting, and
the buffered complete-population interface from those results.
