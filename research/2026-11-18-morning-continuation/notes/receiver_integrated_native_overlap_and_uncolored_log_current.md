# The integrated native raw overlap and an uncolored logarithmic comparison

18 November 2026. ULC29 v1. A single horizon-averaged native Bayes error is integrable in logarithmic age. It bounds the row mismatch between a dominant full original population and fresh independent uncolored reference paths. This permits the latter reference in a signed logarithmic comparison with a finite additive price.

## Native layer cake

Write h=exp(-sigma z), z>=0, and use the fixed SBR row of NST29. Take the bounded own-color stopped deficit d_i=min(r_0,g_i) before the true box exit, set equal to r_0 after exit, exactly as in XDE29. Conditionally on the original bit its expectation at each time s in the fixed physical strip is <=C_H alpha+o_j(1). Use the sharp classical family in its prescribed order, first fixing all finite ranges z<=Z and small positive alpha with alpha Z below a fixed small constant, then taking the classical approximation j sufficiently far. The root's geometric/NST cap setup gives the following direct two-set classifier. For a fixed small b>0, the physical sources with d_i<=b alpha z at that time lie on their own unexited branch and are mutually separated by at least twice the physical noise radius exp(-gamma z), for z>=z_0, alpha z sufficiently small and a structural gamma<1. To verify the use of this separation, on each set the barrier bounds the appropriate raw clipped field near its indicated bit by b alpha z. Two opposite values thus differ by at least 1-2b alpha z. On the indicated physical noise ball their difference is at most exp(-gamma' alpha z), with the sharp family approximation and a smaller fixed gamma' if necessary. The strict inequality follows by taking b sufficiently small and z_0 sufficiently large as in NST29. Possible true exits give d_i=r_0 and are counted in the discarded event. The deterministic decoder only uses these source sets.

Let p_i(s,h) be the observed full original one-block conditional probabilities under TKH29, LTH29, or a core with uniformly integrable ordinary-good error e_*(z) on that noise radius. With
$$
 o(s,z)=\int {p_0p_1\over p_0+p_1}
$$
the native Bayes/truncated-harmonic inequality gives
$$
 o(s,z)\le \sum_i {\bf P}_i(d_i(s)>b\alpha z)+2e_*(z)
$$
on this finite range, up to the common fixed-factor convention for the fair prior. Consequently for every fixed s,
$$
 \int_0^Z o(s,z)\,dz\le
 C\left(1+\sum_i {{\bf E}_i d_i(s)\over\alpha}\right)\le C_H+o_j(1)/\alpha .   \tag{1}
$$
The right side uses the elementary tail integral (not separate Markov inequalities at each z). For T uniform on any fixed interval I with T-h in the stipulated strip on the age range, the same bound holds after averaging int o(T-h,z) dz: first integrate T, put s=T-h at fixed z, enlarge to the fixed physical strip and apply (1) in s. Its constant includes the strip-length to |I| ratio and is independent of Z. The approximation index is taken to make the displayed o_j/alpha small at each prescribed alpha, with all finite classifiers on their actual classical box. For a bias rho in (0,1/2] below, constants in the relative row estimate are uniform for rho<=1/2.

## Conditional mark contrast of an independent reference

Let k original-bit copies have full dominant density x=product p_0 on the common physical age under consideration. The rare y is its independent original-color-1 qth-failure subdensity. Put p_rho=(1-rho)p_0+rho p_1, b=product p_rho. These are genuine independent full reference paths with their own independently biased immutable bits. In each moving coordinate d their conditional physical coefficient at fixed mark satisfies
$$
 A_b^w-A_x^w=\pi_d(A_{p_1,d}^w-A_{p_0,d}^w),\qquad
 \pi_d={\rho p_{1,d}\over(1-\rho)p_{0,d}+\rho p_{1,d}}.
$$
The common deterministic observer mark cancels. Also int x pi_d^2<=int p_0 pi_d<=2 o(s,z) for rho<=1/2 (indeed pi_d<=p_1/(p_0+p_1)). Let Y=y+epsilon b and t=y/Y. Its row contrast versus x is the sum of t(A_y-A_x) and (1-t)(A_b-A_x). In the small translated direction both t and 1-t, and pi_d, have bounded relative log differences because their numerator and denominator are positive convolutions obeying TKH's uniform small-shift comparison. The posterior centered physical row differences are bounded by R and their small-shift changes by C R eta, as in PBS29. Thus the actual moving-axis squared contrast calculation in OSR29 applies with attenuator t+(1-t)pi_d. On large marks the same pointwise envelope at both true endpoints suffices. Positive Mellin/prior integration, or SLC29's unweighted integral of the frozen Brier current after subtracting a fixed epsilon floor where needed for convergence, gives the frozen logarithmic loss bound
$$
 d_s\int x\log(Y/x)\big|_{\rm frozen}
 \ge -{c\over h}\sum_{d=1}^k \int x[t+(1-t)\pi_d]^2 ds
            - \int {x\over Y}\,d\xi_1 .                              \tag{2}
$$
Here c is per axis and xi_1 is the true original rare receipt. To obtain (2) without subtracting any divergent prior terms, first differentiate the signed integrals of xu(a;Y)-xu(a;x) on finite log-prior ranges, where the baseline with the identical x has zero physical derivative and constant integrated mass. Pass the range endpoints to infinity using int(xu^2(1-u))da=x/2, int e^a(1-u)^2 da=x/Y, the true fixed-floor lower Y>=epsilon(1-rho)^k x, and finite log moments from LTH29 or explicit matching moment hypotheses. This also explains the fixed positive floor convention for (2).

Put H_rho=int x log(1+y/(epsilon b)) and B=int x log(b/x). Initially and finally,
$$
 k\log(1-\rho)\le B\le 0
$$
because b>=(1-rho)^k x and both are probability measures. In particular only |k log(1-rho)| can be lost on subtracting the net change of B. If epsilon=epsilon_0(h/H)^M, its explicit signed derivative contributes +(M/h)int x t. Convexity gives [t+(1-t)pi]^2<=t+(1-t)pi^2. Thus for M>=ck the coarse-to-fine comparison following from (2) is
$$
 H_{\rho,f}\ge H_{\rho,c}-|\!k\log(1-\rho)|
   - c\sum_{d=1}^k\int {1\over h}\int x\pi_d^2\,ds
   -\int {x\over y+\epsilon b}\,d\xi_1 .                            \tag{3}
$$
After ordinary independent-T averaging the middle price is at most C k uniformly on the finite z range from (1), since ds/h=sigma dz. Another bound is C k rho Z/(1-rho), using int x pi_d<=rho/(1-rho). The better bound can be taken. The complete source in (3) has not been replaced by the elementary probability of failure.

For reference, at a full rare receipt, if the rare surviving denominator is instead replaced just by its b term, the genuine direct price is at most epsilon^(-1)(1-rho)^(-k)|xi_1|. At a fixed positive time its ordinary rare-good factors can also be compared with the full p_0/p_rho: int g_1 p_0/p_rho<=rho^(-1)int p_0p_1/(p_0+p_1) times a harmless bias-dependent constant (p_rho>=rho(p_0+p_1)). This gives polynomial-scale conditional improvements when available from the native raw classifier. A stopped dominant x would supply additional ordinary-good separation but its own true sink and its deviation from the full p_0 posterior have to be included. No uniform intermediate-scale receipt bound adequate for the exact target follows from the direct estimate in (3).

Sources: NST29 v2 a0fbac212c45452d907074e56c23cd70ff49eb03, audit 9b06d00837ef97e6fb7a3ce71d47c8c7761e4c5c; XDE29 v2 4234bb2df5996d237dbf5afa39ab79056f989475, audit 71df9e8fed2a6d18daea7f15ddf7ca266c6b4d94; OSR29 v1 825c5b088b9cbf7f1a816b08df24c8c3407499ee, audit ccd3e67dce977f51641908c3849b1ca6479c24c2; LTH29 v1 6679b3c62d035ba8a828de4850313dcc88c04ddd, audit 7900ef4f9b36e509e1f1415c4c955c8bde816f6c; SLC29 v1 a7e35cf7c449da15da7df2239a48882fa4444ec7. The layer-cake input (1) is for the same original comparison row and full original populations used in the conditional contrast.
