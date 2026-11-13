# Independent audit of pure-recent Bellman supremum fidelity

Date: 2026-11-13 UTC. Auditor: /root/current_bound.

Audited exact source:
notes/pure_recent_bellman_supremum_fidelity_and_work_potentials.md,
PRS v2, Git blob f120a649cca1330799b33b2e262f122b671f4a2d,
under research/2026-11-13-continuation/.

Verdict: **NO_GAP_FOUND in the stated auxiliary scope of PRS v2**.
The earlier v1 a4c9988beb299fcb0e447214e0084da541f98a5b needed the
explicit log(c_R)>=1 domain in PRS10. V2 repairs that domain and makes
the baseline-work list precise. This review binds only to v2.

## 1. Independently reconstructed maximal estimates

On the pre-reward interval the exact changed-law drift of V_n is bounded
above by a_n, and 0<=V_n<=1. Hence
(1-I)[V_n+a_n(T1-t)] is a nonnegative supermartingale and
I[1-V_n+a_n t] is a nonnegative submartingale. Their initial and terminal
expectations, respectively, are O(d_n) by the cited FRT endpoints.
Applying the maximal inequalities separately and summing gives
P(E_n>u)<=C min(1,d_n/u). The argument controls the actual path supremum;
it does not interchange expectation and supremum.

The final-count likelihood is used at its correct terminal time H:
gamma^{N_H} is bounded by a structural constant times its true changed-law
density. Thus the same tail estimate holds with final-count weight.
Integrating p u^{p-1} min(1,d_n/u) on (0,1) gives C p d_n/(p-1) for
p>1, and C d_n[1+log_+(1/d_n)] for p=1. The terminal count includes both
halves of the actual even channel and dominates the product-event count.

For the PBA random-start baseline, all reward is after S0 and the drift
before T1 is -J_n<=0. Its terminal absolute near-bit error follows from
its initial receiving error and E int J_n<=C d_n by binary affinity.
The same maximal proof therefore gives PRS9 after averaging the original
birth-time fibers. No fiberwise native error is divided out.

## 2. The source-age cancellation is pathwise and uniform

At each actual product birth S, for t>=S,
|V_n(t,Z_t)-I|^p<=E_n^p. The age kernel has integral at most one.
Tonelli consequently bounds the entire recent time integral by
N_H E_n^p before taking expectation. This proves PRS7--8 with no 1/h.

The path after each event is the actual full continuation. No future
event is inserted as an incoming predictable compensator. A predictable
restriction on eligible births merely decreases these nonnegative
expressions. Keeping a birth coordinate preserves the estimates; if it
is later observed in a current, its actual boundary birth measure must
also be retained. PRS is not a proof that exposing that coordinate leaves
an unrelated source formula unchanged.

## 3. Count-weighted accelerated likelihood and its repaired domain

I checked PRS10 using the composed density, rather than treating the
broad count as Poisson under the original untilted baseline. Conditional
on S0=s, that count is Poisson with mean a_R(H-s) under the intermediate
ground-state law. The ground-state factor is bounded above uniformly.
Changing to that law gives

  E_P (Z_R M_H)^q
  <= C^{q-1} exp[-q a_R(c_R-1)(H-s)]
           E_Pois(a_R(H-s))[c_R^{qM_H} M_H^q],

integrated over s. Exponential tilting changes the Poisson mean to
a_R(H-s)c_R^q. For log(c_R)>=1, q=q_R lies in (1,2] and
c_R^q=e c_R. Its q-moment root is bounded by
C(1+lambda_R H). The remaining exponential is exp(C_H R^2).
This proves the corrected PRS10 uniformly over the original random birth.

For clarity, the v1 phrase suggesting the same optimized bound for all
smaller R was false as a uniform statement: q_R tends to infinity as
R decreases to one, and the Poisson count norm is unbounded. V2 restricts
PRS10 to the exact range needed by PRS12 and the slow large-R diagonal.
For an individual smaller fixed R a fixed Holder pair is legitimate,
with its corresponding different error exponent.

Holder with the conjugate exponent ell_R, followed by PRS9 at p ell_R,
gives the stated d_n^{1/ell_R} factor. The count prefactor
1+R^2 cancels the normalization lambda_R=a_*R^2. This cancellation
uses the source count normalization, not an assumption
lambda_R h is large. The aggregate count is not called Poisson after
mixing S0.

## 4. Work potentials, instantaneous work, and the diagnostic

For t>=S, either cumulative work K[S,t] or future work K[t,H] is bounded
by K[S,H], hence by the full nonnegative path work K. Integrating the
age kernel first gives the PRS13 bound N_H K. FRT's exact final-count
work bounds and the count-likelihood Holder argument give PRS14 for
the enumerated baseline work functionals.

V2 explicitly lists J_n, truncated absolute curvature and old baseline
predictable jump energy, with the full curvature limit obtained in the
fixed-law order. The optional old jump-square sum may be handled with
its separate UBR moment bound. A first-moment compensation identity for
the accelerated predictable jump energy does not by itself supply the
baseline moments used here; v2 correctly excludes that inference.

For a future-work potential the count/age weight at t is measurable at t.
Conditional expectation under the same Markov continuation therefore
legitimately replaces future path work by its phase potential. It does
not replace the actual occupation.

For an instantaneous density only the bound h^{-1}N_H K follows directly.
The age-process counterdiagnostic is correct: K_epsilon<=epsilon N_1,
and every conditional future expectation is <=2epsilon, whereas the
last-event age has density e^{-a} on 0<a<t. With h=epsilon its contribution
to E[L_h k_epsilon] on t>=epsilon is exactly bounded below by

  [1-exp(-(1+epsilon))]/(1+epsilon).

Thus all stated small work/potential/moment inputs coexist with a
nonvanishing recent instantaneous-work expectation. The example is
explicitly auxiliary and does not refute a native kinetic estimate.

## 5. Fixed-law passage and retained scope

For fixed native index and actual law, the phase path has almost surely
bounded cadlag range on the compact time interval. Local-uniform V_n
convergence gives convergence of its path supremum. The source-age
integral of the difference is bounded uniformly in h by final count
times that supremum; the count is integrable on each fixed law.
This justifies the asserted uniform-in-h near-bit passage.
The appropriate same-law Fatou argument, rather than supremum
convergence of derivatives, passes nonnegative work.

No sharp normalized spatial/time modulus is transferred from the original
W-derived decoder to V_n. No copied fine face, source/death sign, literal
instantaneous curvature trace, or new current estimate is supplied by PRS.
Its legitimate use in TGL/RPI-type arguments requires the SAME field,
law, observation, and all remaining explicit score factors.

## Exact dependencies inspected

I read the full PRS v1 and corrected v2. I also inspected the exact source
statements and proofs needed from:

- FRT v1 8043f6a74c4fccd4a6772301cd2063ccba6fdb4a;
- BPF v1 8e762cf83639c06a399b61a1e9e24fbe2ea8870d;
- UBR v1 4eb56152a329ef4909724bda8c24642ce5ac19d4;
- PBA v1 6ed9e7cb2d2a43adc05cb9915f2e22f5b4267abf.

Those inputs' separate foundational audits are not enlarged by this
review. The calculation above independently checks the new supremum,
age-kernel, counted-likelihood, and limiting steps. This is a scoped
written mathematical audit, not machine-checked formal verification.
