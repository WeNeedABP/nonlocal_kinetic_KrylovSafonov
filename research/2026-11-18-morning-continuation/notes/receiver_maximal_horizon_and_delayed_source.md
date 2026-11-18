# Actual failure times on a maximal-function horizon and delayed removal

18 November 2026. MHR29 v1. This gives a common ordinary horizon with simultaneous all-radius time control for the true native one-block failure marginal, even when that measure is singular. It quantifies a smooth delayed-removal experiment at that same horizon.

Fix the original conditional laws and the OTR29 finite cap, thresholds and notation. Let mu_i be the subprobability measure of one's actual individual failure time on the physical strip, including initial mass, with mass <=a under each color. Extend by zero to the real line. Let I be a fixed positive-length interval of admissible absolute horizons and H<=inf I a fixed initial age. There is a subset I_good of I of measure at least |I|/2 on which for every u>0 and both colors
$$
 \mu_i([T-u,T])\le A_I a u,\qquad A_I=C/|I|.                         \tag{1}
$$
This is the weak (1,1) interval maximal estimate for finite measures: a violating backward interval is contained in its concentric double centered at its right endpoint, so its center belongs to a centered maximal exceptional set. The elementary disjoint-interval covering argument, or the one-dimensional Hardy--Littlewood maximal inequality for measures, gives measure <=C a/(A_I a) per color. Increase C for their union. The assertion is vacuous when a=0. Endpoints can be obtained by increasing u slightly; individual fixed positive times are atom-free by OTR29. Formula (1) makes no assertion that mu_i is absolutely continuous on the strip.

For k independent original paths conditional on their common bit, (1) implies that the probability of at least l specified or unspecified distinct individual failures in [T-u,T] is bounded by (A_I a u)^l for any fixed l indices and by binom(k,l)(A_I a u)^l for some such indices. The independence is used at fixed T after choosing the good deterministic set from the unconditional conditional-bit marginals. In particular the same T works for every time radius and for both conditional physical populations at that chosen finite family of parameters.

Here is a dynamically distinct optional comparison. Monitor the original k trajectories and all their genuine first individual failures, with the global qth failure tau. Instead of killing the tuple immediately at tau, retain it and activate an additional independent hazard K/(T-s) thereafter, K>0. Assume monitoring starts at s=0 and every earlier qth failure is included; for a qth time tau=0 the same formula applies. Conditional survival to s<T after tau is ((T-s)/(T-tau))^K. Before tau the weight is one. This is an actual randomized delay with no phase jump at tau; the observed removed point at a delayed death is its contemporaneous original phase. It is a different subpopulation from OTR's hard qth stop. Its smoothed source at physical s is (K/h) times the genuinely retained post-trigger subdensity, hence <=(K/h) times the entire rare subdensity y. In SLC29's signed comparison (2) this whole actual source is absorbed whenever M>=c/2+K under its other stated hypotheses.

At the terminal sampled time s_f=T-h_f write N_f for the number of original individual failures before s_f. Let p>=q and l=p-q+1. On {N_f>=p}, by the original ordering at least l distinct failures lie between tau and s_f, inclusive, even if some initial times coincide. If tau is one of several simultaneous initial failures, the same statement follows using closed intervals. For 0<h_f<T split the age v=T-tau into dyadic shells [2^n h_f,2^{n+1}h_f] up to the bounded physical strip. Then by (1)
$$
 \mathbb E_i[{\bf1}_{N_f\ge p}(h_f/(T-\tau))^K]
 \le C_{k,I,H_*}\,(A_I a)^l
 \begin{cases}
 h_f^K,&K<l,\\
 h_f^l(1+|\log h_f|),&K=l,\\
 h_f^l,&K>l ,
 \end{cases}                                                         \tag{2}
$$
where H_* bounds all T and constants may also depend on K,l. Indeed on a shell the weight is at most 2^(-nK) and the probability of l failures in the final backward interval of length 2^(n+1)h_f is at most binom(k,l)(A_I a 2^(n+1)h_f)^l. Summing the resulting bounded geometric interval proves (2). The bound may always be capped by the unconditional probability binom(k,p)a^p. No unproved density estimate in physical time is used.

For the actual final classifier with k majority decisions, choose q<=p<=ceil(k/2). On the event fewer than p original individual failures have occurred, at least k-p+1 genuinely good outputs remain. Its mistake mass is at most 2^k e(h_f)^(k-p+1-floor(k/2)) for the common conditional decoder error e. On the complementary event the leaked surviving mass is bounded by (2). These are the two terms of the true rare mistake bound in the delayed comparison. A full dominant population can use its ordinary independent per-block probability of failure/mistake, as in SLC29. To apply this at the selected subset of horizons all coarse supplies and auxiliary mismatch terms must pertain to the same selected set, or be averaged/rechecked there; an unconditional lower average need not survive arbitrary conditioning. A uniformly valid coarse lower does survive.

This check shows where the power of several actual recent failures enters a common-horizon face. Under the elementary source absorption just given, the floor also decreases with exponent c/2+K, which can be larger than min(K,l). Thus (2) alone does not close the unrestricted signed comparison. It certifies a native temporal power missing from a scalar bound on the total qth-event mass.

Sources: OTR29 v2 5780e52b21a7af809adce18deb7db5d09d29389e, audit d5190ba9f2d942112d2587b01f9521da192aff58, for genuinely independent conditional paths and event conventions; SLC29 v1 a7e35cf7c449da15da7df2239a48882fa4444ec7, audit 9c2b55706b5b2ad978380fdae6995db4574f3cf2, for the directed logarithmic removal and its exact reserve. The ordinary one-dimensional maximal estimate uses finite measures and not any elliptic or kinetic regularity theorem.
