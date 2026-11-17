# Independent audit of the broad fast-reset focal terminal test

Date: 2026-11-17 UTC. Auditor: /root/audit_pressure.
Candidate: FRT27 v1,
`notes/alternative_fast_reset_focal_torus_trace_obstruction.md`,
Git blob `1bfb6880a743e0107812aaa3e5eb2c46d694ee79`.

**Verdict: NO_GAP_FOUND at the stated auxiliary scope.** The same complete
natural residual, broad finite reset, weak Brownian limit, and positive
terminal-TV discrepancy are compatible as claimed. This is written
mathematical review, not formal verification. The candidate supplies
neither a native two-color counterexample nor a time-position occupation
counterexample.

## 1. Genuine residual flight and exact focal scaling

The original scalar multiplier a((X_1+(T-t)V_1)/r_n) has fixed positive
bounds and is even in every original physical mark. Removing the stated
genuine eta channel from its full natural generator leaves a conservative
residual. Replacing only that finite channel by rate n and N(0,n Id)
receivers is therefore an actual interlaced process. No non-even natural
drift is silently removed.

I previously independently reviewed GHC27 v1,
8c9abb0ca55891f7939345b1d1786cb199bdbc34; that written review is
`audit_pressure_uniform_ground_hellinger_comparison.md`,
94b4d30d3b635263b8fe4dddcf279e5b53cc6a2d. Its uniformity in the
incoming phase and velocity is exactly what FRT5 requires. The cost
sqrt(h)+a_*h is independent of the individual row derivatives.

For F=X_1+(T-t)V_1, transport cancels pathwise. Projecting the original
full isotropic stable measure onto W_1 and rescaling the mark yields
the exact multiplier (T-t)^sigma/r_n^sigma, with no odd compensator.
With r_n=n^(-1-1/sigma) and h=A/n, its integrated clock is
A^(1+sigma)/(1+sigma). I checked the exponents directly.

The newly reset phase has Gaussian standard deviation
(A/n)sqrt(n)/r_n=A n^(1/2+1/sigma). Its wrapped-Gaussian estimate is
uniform in the actual premark position. In the complete last-reset
identity, the rate-n survival factor is independent of the residual
path. Thus averaging over that identity is legitimate even though the
premark history and the physical row remain dependent.

Changing variables L=A n^(1/2+1/sigma) bounds the integrated wrapping
error by C n^(-1/2-1/sigma); averaging the uniform residual-flight
comparison gives C n^(-1/2). The omitted age tail and no-reset atom
are exponentially small. This reconstructs FRT10 for the actual full
fast law, rather than for a substituted deterministic-age cohort.

## 2. Strict bias after the random-age mixture

For the circle generator a L_sigma, pi=a^(-1)/Z_a is invariant and
the operator is self-adjoint in L2(pi). Its Dirichlet form is the
constant stable form divided by Z_a. Choosing the Haar mean in the
variance minimization and using a>=lambda gives the claimed gap
at least lambda kappa_sigma.

The uniform incoming law has density Z_a a relative to pi. Therefore
the observable mean is exactly Z_a<a,P_u a>_pi. The centered spectral
gap estimate gives

    a_bar-int P_u a >=(1-exp(-gamma u))(a_bar-a_har).

The arithmetic-harmonic difference is strictly positive for the chosen
nonconstant positive a. Restricting the Exp(1) age integration to
1<=A<=2 gives precisely the displayed positive d_a. Hence the bias
does survive the random last-flight age; a merely nonzero derivative
at zero would not have sufficed.

The Gaussian limiting endpoint becomes uniform modulo r_n in its first
coordinate. Normalizing the smooth periodic a test to [0,1] proves
the stated TV lower bound in the sup-events convention.

## 3. Full-tail moment and Brownian-limit checks

The strict dimension condition D+2sigma>4 is necessary for the
displayed fourth moments and is retained. The natural receiving-tail
split gives, uniformly in n and all base points,

    |R_n V|<=C(1+|V|),
    Gamma_R(V)<=C(1+|V|^2),
    |R_n |V|^p|<=C(1+|V|^p), p=2,4,
    Gamma_R(V_i V_j)<=C(1+|V|^4).

In particular, the fourth physical jump moment is bounded by
C(1+|V|^4); large receiving jumps are not discarded. Subtracting
the finite eta channel preserves these absolute estimates.

The reset losses -n|V|^p, together with E_Gn|V|^2=O(n) and
E_Gn|V|^4=O(n^2), give the uniform-in-time second/fourth bounds
Cn and Cn^2. Stopping the fourth moment at the actual first exit,
including its overshoot, and dropping only the negative reset loss
gives C n^3/R^4. Consequently sup_t|V_t|/n tends to zero in probability.

The exact corrector identity X+V/n=V_0/n+int R_nV/n+M/n then has
a drift of expected size O(n^(-1/2)). The residual bracket contributes
O(1/n). The reset bracket is exactly int[Id+VV^T/n]dt.

For F_ij=V_iV_j/n, its residual generator has expected size O(1),
its reset generator is n(delta_ij-F_ij), and its martingale bracket
has expected size O(n). Dividing its exact martingale identity by n
gives the uniform averaging FRT18: the endpoint term is bounded by
sup|V|^2/n^2, the drift is O(1/n), and the martingale maximum has
L2 norm O(n^(-1/2)). Thus the full normalized bracket converges to
2t Id. The fourth-jump integrals are O(1/n) for resets and O(1/n^2)
for the residual, so the Lindeberg remainder vanishes.

These checks give tightness and identify every limit with the continuous
martingale of generator Delta. The disappearing corrector transfers
that limit to the continuous position process. This proves the claimed
sqrt(2) Brownian normalization, rather than a Brownian law with an
incorrect factor of two.

## 4. Smooth cutoff and exact finite likelihood

The proposed smooth velocity clipping changes neither the row nor its
complete natural residual before |V| reaches exp(n). The same fixed-n
smooth construction can be coupled there. The already proved stopped
fourth-moment estimate bounds a mismatch by C n^3 exp(-4n), so both
the terminal bias and the weak limit persist. No uniform derivative
bound in n is claimed or used.

The finite marked likelihood contains exactly the rate compensator
exp[-(n-a_*)T] and the receiver/rate factors n G_n/(a_* eta). All are
positive, and the finite marked clock/receivers give a true likelihood.
Its Q-relative entropy is the displayed Poisson rate entropy plus
nT KL(G_n||eta). Since eta has exponent D+sigma in (1+|v|^2), the
Gaussian scaling gives KL=(D/2+sigma)log n+O(1). The logarithmic
remainder is integrable for every D>=1. This verifies FRT20--21.

SRS's fixed-null-terminal-set warning is correctly separated from the
smooth one-mode proof. Positive full-prefix ground likelihoods and
positive finite reset likelihoods preserve that zero event. Neither
argument transfers a time-position Borel classifier through a weak
Brownian limit or proves the existence of a native calibrated code.

## 5. Exact inputs and remaining limitation

The candidate and GHC were read completely. The relevant complete
NML, NLA, ARH and SRS sources were previously read in this research
window, at the versions pinned by the candidate. The moment and CLT
algebra above was reconstructed directly; CAC and CAM are provenance
references, not additional proof premises for FRT3--4.

The audited obstruction is to a GENERIC terminal total-variation upgrade
of this fast-reset weak limit. A time-integrated estimate using the
native two-color fidelity and exact receiving chronology remains open.
There is no adverse finding about the authoritative backward target.
