# A common original reset erases an explicit correlated two-phase Riesz code

Date: 2026-10-26. Provenance: `/root/clock_hessian/general_prior_passive` proposed the correlated product family and its nonresonant Fourier support. `/root/clock_hessian` proposed the physical reset route. Both independently reconstructed the Parseval estimate and last-reset contraction; the child writes the complete argument here.
Status: proved specified-architecture obstruction under the actual full kernel. No general correlated-relay theorem or Hölder resolution is claimed.

## JRC1. Actual free-frame phases and the tested family

Work in d=1 on `[0,T]`, with backward kinetic transport `X'=-V`. Fix ONE spatial phase scale epsilon>0 throughout the entire argument and set

    U_r=(X_r+rV_r)/epsilon mod2pi,
    W_r=(X_r-(T-r)V_r)/epsilon mod2pi.              (JRC1.1)

Both unwrapped coordinates have zero transport derivative. A velocity jump w sends them to `(U+r w/epsilon,W-(T-r)w/epsilon)`. Use the GLOBAL UNSTOPPED process and assume its actual common kernel is periodic jointly in these fixed torus coordinates. No physical spatial/velocity exit or killing is imposed: such exits generally depend on the unwrapped lift cells and can destroy torus Markov closure. Local target exits would need a separate paid interface. The phase pair then closes as a time-inhomogeneous Markov process with generator

    L_r phi(U,W)=PV integral [phi(U+r w/epsilon,
                         W-(T-r)w/epsilon)-phi(U,W)]
                         b(r,U,W,w)|w|^(-1-sigma)dw,
    lambda<=b<=Lambda,   b(r,U,W,w)=b(r,U,W,-w).    (JRC1.2)

For a literal construction use finite smooth finite-shell coefficients with one additive constant small-jump baseline, allowing finitely many deterministic parameter changes. All microscopic jumps are retained. More generally the argument applies to an existing phase Markov family admitting the finite reset decomposition below; it does not assert existence of arbitrary rough limiting laws.

Fix `0<eta<=1/4`, positive INTEGERS with `n_j>4 sum_(i<j)n_i` for j>=2, and arbitrary phases alpha_j,beta_j. Relative to normalized two-torus Haar measure H, define

    p_+(U,W)=product_(j=1)^N
        [1+eta(cos(n_j U+alpha_j)+cos(n_j W+beta_j))],
    p_-(U,W)=product_(j=1)^N
        [1-eta(cos(n_j U+alpha_j)+cos(n_j W+beta_j))]. (JRC1.3)

Every factor is positive, and strong lacunarity makes the constant Fourier coefficient exactly one. These are probability densities. They are correlated within each digit: its mixed cosine moment vanishes despite nonzero separate means. Their sum-angle marginal is exactly Haar, since no nonzero mode `(k,k)` occurs. Thus the Haar sum-angle condition alone does not exclude this family.

Let mu_+(r),mu_-(r) be actual TORUS phase laws of two label populations under the one common kernel. On `[s,t] subset [T/3,2T/3]`, suppose for almost every r that

    TV(mu_+(r),p_+(r)H)<=delta,
    TV(mu_-(r),p_-(r)H)<=delta.                     (JRC1.4)

Assume the same paired approximation at the endpoint t. Arrays and phases may undergo arbitrary FINITE deterministic switches, provided eta is fixed, all arrays obey the stated integer lacunarity, their least frequency is at least n_*, and their digit counts are at least N_*. Both signs use the same array and phases at each age. No switch-count bound is used. The common kernel must remain periodic on the SAME fixed epsilon torus and retain an explicit actual process; changing epsilon during the argument is excluded.

These are phase-decoding assertions. The physical real-lift cells may carry additional information; no conclusion about their TV distance is inferred from torus TV.

## JRC2. The two product laws carry an almost perfect bit

Put `S_N=sum_j[cos(n_j U+alpha_j)+cos(n_j W+beta_j)]`. The dissociated Fourier expansion gives

    E_(p_+) S_N=eta N,   E_(p_-) S_N=-eta N,
    Var_(p_+) S_N=Var_(p_-) S_N=N(1-eta^2).        (JRC2.1)

Each separate cosine has mean plus/minus eta/2 and second moment one half. Different digits have the product of their means. Within one digit the mixed cosine moment is zero. These identities prove the variance without an independence assumption.

The decoder sign(S_N) therefore has error at most

    e_*=(1-eta^2)/(eta^2 N),
    TV(p_+H,p_-H)>=1-2e_*.                         (JRC2.2)

At an endpoint satisfying (JRC1.4),

    D(t):=TV(mu_+(t),mu_-(t))>=1-2e_*-2delta.      (JRC2.3)

For switched arrays replace N by N_* in the upper error bound.

## JRC3. One finite original jump subchannel averages the code to Haar

Set

    P=2pi epsilon/T,
    q_P=lambda(2P)^(-1-sigma),
    gamma=q_P P=lambda 2^(-1-sigma)P^(-sigma).      (JRC3.1)

On `[P,2P]` the original velocity-jump kernel dominates constant density q_P. It therefore contains a state-independent rate-gamma subchannel with a uniform increment on that interval. This is a component of the SAME full kernel. Subtraction leaves a nonnegative residual, interpreted with the original principal-value convention or equivalent compensating drift for its finite asymmetric annulus. For the finite-shell class the residual still has an explicit additive-path/finite-proposal construction. This is not a physical position reset or a velocity-to-H replacement.

Write theta=r/T. In phase variables the subchannel convolves with a uniform u in `[2pi,4pi]` and increment `(theta u,-(1-theta)u)`. Denote this torus kernel by R_r. Its multiplier satisfies

    |hat R_r(k,l)|=|sin(pi z)/(pi z)|,
    z=theta k-(1-theta)l,                          (JRC3.2)

with value one at z=0.

A nonzero Fourier mode of (JRC1.3) chooses at most ONE of `+n_j U,-n_j U,+n_j W,-n_j W` at each digit. If j is its largest active index, that dominant frequency lies in one coordinate. The sum of the magnitudes of all smaller contributions in BOTH coordinates is less than n_j/4. Therefore, for theta in `[1/3,2/3]`,

    |theta k-(1-theta)l|>=n_j/6,
    |hat R_r(k,l)|<=6/(pi n_j).                    (JRC3.3)

Uniqueness of the Fourier representation follows from the same lacunarity. The total squared coefficient mass with largest active index j is exactly

    eta^2(1+eta^2)^(j-1).                          (JRC3.4)

There are four choices of magnitude eta/2 at that digit, while each earlier digit contributes mass `1+eta^2`. Parseval yields

    ||R_r p_+ -1||_2^2, ||R_r p_- -1||_2^2
       <=C sum_j eta^2(1+eta^2)^(j-1)/n_j^2
       <=C eta^2/n_1^2.                           (JRC3.5)

The constant is uniform in N because `n_j>=4^(j-1)n_1` and `(1+eta^2)/16<1`. Arbitrary phases change no squared coefficient magnitude. By L2-to-L1 and the triangle inequality,

    TV(R_r(p_+H),R_r(p_-H))<=C eta/n_1.

Markov contraction transfers this to the actual priors:

    TV(mu_+(r)R_r,mu_-(r)R_r)
                <=q:=C eta/n_*+2delta.            (JRC3.6)

This erases the FULL correlated torus label, not merely its separate coordinate means, uniformly over all the allowed finite deterministic refreshes.

## JRC4. Last-reset decomposition gives the physical-time obstruction

Let P^res_(u,t) be the common residual transition family, including its compensation. The rate-gamma reset proposal clock is independent. Decomposing according to its LAST reset in `[s,t]`, with `Delta=t-s`, gives for each population

    mu_i(t)=exp(-gamma Delta) mu_i(s) P^res_(s,t)
       +integral_s^t gamma exp(-gamma(t-r))
                         [mu_i(r)R_r] P^res_(r,t) dr. (JRC4.1)

The prior at r is the full original law before that reset. The exponential is the probability of no subsequent reset, and the residual evolution retains every other original jump. Deterministic ages have no reset atom. This is also the bounded finite-reset variation-of-constants identity; no derivative of a TV norm is required.

Subtract the populations and use TV contraction of the residual family. Then

    D(t)<=exp(-gamma Delta)D(s)
                  +(1-exp(-gamma Delta))q
         <=exp(-gamma Delta)+(1-exp(-gamma Delta))q. (JRC4.2)

Together with the endpoint lower bound this gives the exact necessary inequality

    (1-q)(1-exp(-gamma Delta))
       <=2(1-eta^2)/(eta^2 N_*)+2delta.             (JRC4.3)

For sufficiently large n_* and N_*, and small delta, q<=1/2 and the right side is at most 1/4. Applying `-log(1-z)<=2z` for z<=1/2 yields

    gamma Delta<=C[1/(eta^2 N_*)+delta].            (JRC4.4)

On the complete central interval `[T/3,2T/3]`,

    T^(1+sigma) epsilon^(-sigma)
                     <=C[1/(eta^2 N_*)+delta].     (JRC4.5)

Here C depends on sigma,lambda and fixed numerical geometry. For fixed eta this excludes persistence of the specified near-perfect correlated family when `epsilon<<T^(1+1/sigma)`, the intrinsic small-phase regime at fixed physical horizon. No number of allowed finite deterministic parameter refreshes removes the bound.

This conclusion concerns the fixed torus phase decoder only. It does not say that the unwrapped physical phase loses all information, and it does not permit rescaling the torus between refreshes while silently discarding its cell record.

## JRC5. A version-independent original-posterior energy lower bound

At one age give the two labels equal probability. Let Z be current torus phase, `m(Z)=P(I=1|Z)` any measurable posterior version in `[0,1]`, and Z' its endpoint after applying R_r with I unchanged. Put `B_pre=E[(I-m(Z))^2]` and `D_R=TV(mu_+R_r,mu_-R_r)`. Every prediction using Z' has squared loss at least the optimal post-reset Bayes variance. The latter is at least `(1-D_R)/4`, because binary posterior variance is at least half the binary Bayes classification error. The square triangle inequality gives

    E[(m(Z')-m(Z))^2]
                   >=(1-D_R)/8-B_pre.             (JRC5.1)

This holds for EVERY chosen posterior version at destinations, even outside the current law's support. It requires no posterior derivative or current-law density.

Under the product approximation, `D_R<=q` and `B_pre<=e_*+delta`, by the available decoder. For example, if `q<=1/2` and `e_*+delta<=1/32`, (JRC5.1) is at least `1/32`; these hold after taking N_*,n_* sufficiently large and delta sufficiently small. Since the ORIGINAL kernel contains the reset subchannel, its jump energy for this torus posterior is at least `c gamma` at that age. Integrated over the read window, it costs at least `c gamma Delta` in original posterior energy.

A separately established upper budget for that posterior energy may be combined with this lower bound. This note does not identify a general solution color with the torus posterior or assume that additional interface. JRC4 already proves the family obstruction without it.

## JRC6. Remaining correlated families

For any square-integrable torus density p, Parseval gives the exact reset identity

    ||R_r p-1||_2^2
       =sum_((k,l)not=(0,0)) |hat p(k,l)|^2
          |sinc(pi[theta k-(1-theta)l])|^2.         (JRC6.1)

The tested axial-digit products have controlled Fourier mass and uniform nonresonance, making this small. Another family could carry label contrast near the moving resonant line or have much larger Fourier mass away from it. No general spectral compactness or density estimate for all actual phase laws has been proved. Pure-position majority occupation is separately restricted by MCO; that does not cover every moving-resonance full-phase code.

The complete target and an unrestricted correlated X→V→X relay remain open. This result excludes one explicit genuinely correlated near-perfect code family under the full original kernel, including finite deterministic refreshes, without assuming independent phase biases or uninterrupted branch residence.
