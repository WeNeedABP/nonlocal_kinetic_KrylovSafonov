# A spatial ballistic observation retains the exact source and fine closure

Date: 2026-11-14 UTC. Author: /root/covariance_gate.
Abbreviation: **SBO**, version 1.
Status: proved auxiliary reduction; independent audit requested. The native
spatial coefficient covariance remains open.

This note removes the auxiliary velocity output from the PRC-C experiment.
It defines a NEW posterior, rather than substituting it into the old joint
current. Its purpose is to make the remaining spatial obligation explicit.
The separate TSP note instead keeps the old joint posterior and pays only
its transverse translations. These are two different reductions.

## 1. Same original population, fewer observed variables

Use the exact original first-product population

    M_t = int_a^min(t,b) B_s^orig P_(s,t)^orig ds,
    B_s^orig(dx,dv,di) = m_(s,i)(dx) r_0(v)dv,
    M_a = 0,

with all unchanged continuations, tails, and native exit conventions. Keep
the same buffered artificial terminal interval b<T_-<T_+<T_1, and write
t=T-tau. Let Z be an independent standard Gaussian and epsilon>0 be FIXED
along each characteristic. Set

    F = X_t + tau V_t + epsilon Z,
    dN^x = a_0^(-1) g_0(V_t) h(F) dM_t dgamma(Z),
    a_0 = int r_0(v)g_0(v)dv.                             (SBO1)

Here g_0(v)=exp(-<v>^beta), h(f)=exp(-<f>^beta), 0<beta<1,
are the same JBP weights. The velocity mask Y is not sampled or observed.
Its independent integral would be one, so N^x is precisely the (F,I)
marginal of the joint JBP experiment. Define its own densities and posterior

    p_i^x(f) = a_0^(-1) h(f)
         int g_0(v) phi_epsilon(f-x-tau v) M_(t,i)(dx,dv),
    p^x = p_0^x+p_1^x,       u^x = p_1^x/p^x,
    R^x = int p^x u^x(1-u^x)df.                          (SBO2)

When the total population is nonzero, the Gaussian makes p^x positive.
The usual zero-population convention defines R^x=0. Data processing gives
R^x>=R^(F,D), but this inequality is not used to assert any new current
comparison.

## 2. Exact current and source legality at a fixed floor

For fixed x,Z define G(v)=g_0(v)h(x+tau v+epsilon Z). Physical jumps
send F to F+tau w. At a positive symmetric physical cutoff ell put

    J_ell^x = E_(N^x) [-G(v)^(-1) int_(|w|>ell)
        q(x,v,w){G(v+w)[I-u^x(F+tau w)]^2
                        -G(v)[I-u^x(F)]^2} nu(dw)],
    nu(dw) = |w|^(-d-sigma)dw.                           (SBO3)

The Gaussian kernel

    K_t(f;x,v)=g_0(v)phi_epsilon(f-x-(T-t)v)

obeys (partial_t+v dot grad_x)K_t=0. Its paired small-mark difference
has output L1 norm at most C_epsilon |w|^2, uniformly in the parent,
and its full large-mark difference has L1 norm at most 2. Thus the
same original weak source equation proves the L1 identity

    partial_t (p_i^x/h)
       = a_0^(-1) int L_q^v K_t dM_(t,i)
         +a_0^(-1) int K_t dB_(t,i).                    (SBO4)

The density curve is absolutely continuous in output L1. The concave
Bayes integrand p_0 p_1/(p_0+p_1) has bounded gradient
((u^x)^2,(1-u^x)^2), so the PRC-L concavity-sandwich chain rule applies.
Gaussian relative scores and their deterministic shifts give, for each
finite p and at this fixed epsilon,

    ||Delta_(tau w) u^x||_(L^p(p^x)) <= C_(p,epsilon)|w|,
    ||delta^2_(tau w) u^x||_(L^p(p^x)) <= C_(p,epsilon)|w|^2,
                                                   |w|<=1. (SBO5)

The constants include the structurally bounded population mass. These
follow exactly by differentiating only the Gaussian, taking conditional
Gaussian moments, and comparing a shifted Gaussian by its likelihood
ratio. No derivative of q or physical parent density is required.
Together with bounded logarithmic derivatives of G, SBO5 justifies
the strong small PV passage in SBO3. The large part is handled by
the original finite mark measure and bounded receiving G, not by
integrating Gaussian shift constants over large marks.

Consequently the COMPLETE current J^x=lim_(ell downarrow0)J_ell^x obeys

    partial_tau R^x(T,tau) = J^x(T,tau)-S^x(T,tau),
    R^x(T,T-a)=0,                                       (SBO6)

where

    S^x = a_0^(-1) 1_(a,b)(T-tau)
          E_(B_(T-tau)^orig,Z)
             [g_0(V)h(F)|I-u^x(F)|^2].                 (SBO7)

The source uses THIS spatial posterior. It is not the conditional
expectation of the old joint source loss.

## 3. Source positivity is retained uniformly in epsilon

Conditioning a genuine birth on its original x gives spatial output
density

    K_(tau,epsilon)^x(x;f)
       = h(f)tau^(-d) E_Z eta_g((f-x-epsilon Z)/tau),
    eta_g = r_0 g_0/a_0.                               (SBO8)

For x and f in the retained fixed compact sets, tau in
[T_--b,T_+-a], and 0<epsilon<=1, restrict |Z|<=1. The argument of
eta_g stays in a fixed compact set. Its strict positive minimum and
the positive minimum of h there give a uniform lower bound in SBO8.
The upper bound follows from tau being bounded below and eta_g being
bounded. Hence both retained birth colors have overlapping output
densities with a fixed positive overlap. Their actual retained masses
are those already used in JBP15. The predictor-uniform Bayes lower
bound therefore gives

    int_(T_-)^(T_+) int_(T-b)^(T-a) S^x(T,tau)dtau dT
         >= c_src^x > 0.                               (SBO9)

Equivalently, this follows from JBP's joint predictor-uniform floor:
every spatial predictor is an allowed joint predictor constant in D,
and integration of rho(v-D) in D is exactly one. The direct kernel
calculation makes clear that no propagated density bound was invoked.
As in PRC-C, the already specified vanishing native source errors may
be absorbed once by reducing c_src^x.

## 4. The same native spatial classifier supplies the fine budget

The existing decoder is a function only of the known current time and
the spatial observation F. Its loss in SBO1 is exactly its loss in the
joint experiment after integrating the unused D variable. The established
endpoint-g native fidelity remains valid since h<=1. Also
F-X=tau V+epsilon Z has the same positive displacement-moment bound
used by JBP17/LFB. Thus for every fixed finite M, epsilon<=exp(-M),
and M<=c_f/alpha,

    int_(z_0)^M int_(T_-)^(T_+) R^x(T,exp(-z))dT dz
          <= C_fine^x + o_j(1),                         (SBO10)

with structural constants independent of epsilon, M, and the native
index in the prescribed order. This is a direct classifier upper
bound. It does NOT follow from R^x>=R^(F,D).

## 5. The remaining current is purely spatial coefficient covariance

Set Q_G=qG(v+w)/G(v). Repeating PRC's paired-small product expansion
with this new posterior gives

    J^x <= C_0 R^x - (1/2)D_sm^x - R_lg^x + S_cov^x,   (SBO11)

where C_0 is structural,

    D_sm^x = E_(N^x) int_(|w|<=1)Q_G
                    |u^x(F+tau w)-u^x(F)|^2 nu(dw),
    R_lg^x = E_(N^x) int_(|w|>1)Q_G
                    |I-u^x(F+tau w)|^2 nu(dw),
    S_cov^x = int p^x(f) int_(|w|<=1)c^x(f,w)
                    delta^2_(tau w)u^x(f)nu(dw)df,
    c^x(f,w)=Cov_(N^x)(I,q(x,v,w)|F=f).                 (SBO12)

The coefficient is even in w and satisfies exactly

    c^x = u^x(1-u^x)(q_1^x-q_0^x),
    |c^x| <= (Lambda_0-lambda_0)u^x(1-u^x).             (SBO13)

All finite-floor terms are integrable by SBO5. Full large receiving
losses remain in SBO11. PRC's weight-ratio errors consume one half
of the original small square and cost C_0 R^x using only bounded
first and second logarithmic derivatives, exactly as before.

Therefore the PRC-C signed-prefix criterion, with each joint quantity
replaced by its superscript-x counterpart, still closes the same native
contradiction. More explicitly, a structural C_1 and vanishing native
error satisfying

    int_T int_(tau_f)^(T-a) exp[-(C_0+C_1)tau] S_cov^x
       <= int_T int_(tau_f)^(T-a) exp[-(C_0+C_1)tau]
              [(1/2)D_sm^x+R_lg^x+C_1 R^x] + E_native   (SBO14)

uniformly over the required fine prefixes would combine with SBO6,
SBO9, and SBO10 to yield the same impossible structural source lower
bound over arbitrarily long finite logarithmic ranges.

SBO14 is NOT proved here. Fewer observed variables remove every
auxiliary velocity score from its statement but do not make the
conditional physical row color independent. Fixed-epsilon constants
may multiply vanishing native errors; they cannot silently become the
risk clock C_1. No frozen-prior universal current sign is claimed.

Exact inherited sources:

- JBP v1, `8435117a14ed78899841d99957ccb64c3d01d5e1`:
  original population, weights, product-source floor, spatial classifier.
- PRC v1, `bcc24c5be9d723a0ef1df376fb913221e30739fc`:
  complete physical current and conditional coefficient expansion.
- PRC-L v2, `1869d07b4d3dfd8eae17a05b2f88b0e8178f6049`:
  fixed-floor Gaussian scores, strong small PV, L1 risk chain rule.
- PRC-C v1: the signed-prefix integration and parameter order; no new
  covariance premise is imported from that conditional theorem.
- TSP v1, `994a4a062bce6ab8b88dc0817ace0b49598c5c65`:
  a separate estimate retaining the old joint posterior, not used in
  the proof of SBO1--14.
