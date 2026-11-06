# Terminal spatial concentration under finitely many autonomous time pieces

Version TSO1, 2026-10-24. **Complete auxiliary candidate; whole review requested.** This refutes a terminal-time strengthening of the unproved spacetime occupation premise UTA in `time_freezing_reduction.md`, frozen `ab8a4f110f7ba2dcc190547be73a2bc157da5ce5`. It does NOT refute UTA itself or the target Holder estimate. Root proposed the transfer mechanism; this author reconstructed the custom-cutoff coupling and law-identification details below.

The starting concentration is N10a--N10c in `source_checks.md`, frozen `0431ed1fe2049231618fa32c3eb9c891c7ec61e6`, dependent on FT1 in `finite_time_nonconcentration.md`, `1adc77b7c3f27f9bce7f4ffe81a709b7b60e4b2d`. Fixed-cutoff time freezing is TFR1--TFR3 at the source version just stated. No uniform limit in the small cutoff is invoked in the time-freezing step.

## TSO1 -- Exact statement

Fix d=1, 0<sigma<2 and 0<lambda<Lambda, and set T=3/4. Fix any one offset u in[0,1) and the TFR dyadic coefficient

\[
 a_0(v)=\lambda|v|2^{-\lfloor\log_2|v|-u\rfloor-u-1}
 \quad(v\ne0),\qquad a_0(0)=\lambda/2.              \tag{TSO1.1}
\]

There are original coefficients k_N which, on a FINITE deterministic partition of [0,T], are autonomous Borel functions of (x,v,w), even in w and between lambda and Lambda; positive cutoffs delta_N; one fixed bounded phase-space box D_R; and open spatial sets U_N in one fixed bounded interval, with |U_N| tending to zero, such that their actual TFR custom-cutoff laws satisfy

\[
 \mathbb P\{X_T\in U_N,\ \tau_{D_R}>T\}\ge\tfrac14. \tag{TSO1.2}
\]

All laws start from the SAME density (2pi)^(-2) 1_[0,2pi)^2. Their small-increment coefficients are a0(v) below delta_N, with the original k_N unchanged above delta_N. Thus the actual bounds are lambda/2,Lambda, exactly the TFR family. The number of time pieces is finite for each N but is not bounded uniformly.

Consequently no terminal spatial uniform-integrability modulus depending only on the structural parameters and this fixed comparison geometry can hold over all these finitely switched laws. A terminal estimate uniform in every deterministic start would also imply the corresponding estimate for this fixed mixture, so that stronger start-uniform assertion is refuted as well.

## TSO2 -- The precise finite-shell property of N10

To avoid confusing its constant level with the lower ellipticity bound, call the N10 coefficient b_N here. For each fixed N it has the form

\[
 b_N(t,x,v,w)=c_N^0+R_N(t,x,v,w),\qquad 0\le t\le T,
                                                               \tag{TSO2.1}
\]

where c_N^0 is a positive CONSTANT in [lambda,Lambda], and R_N is supported at increments |w|>=r_N for some r_N>0. The perturbation may be SIGNED; it is not claimed that b_N-lambda is supported away from zero. The complete coefficient stays in [lambda,Lambda].

These facts follow directly from N10.2: its microscopic coefficient is one constant level plus finitely many disjoint annular cosine terms; after the focus substitution, the smallest physical annular radius on [0,T] remains positive. At T use the constant level. For each N there is a finite L_N with

\[
 \int |b_N(t,x,v,w)-b_N(t,x',v',w)|\nu(dw)
       \le L_N(|x-x'|+|v-v'|),\qquad
 \nu(dw)=|w|^{-1-\sigma}dw,                         \tag{TSO2.2}
\]

uniformly in t. Indeed the finitely many cosine phases are smooth with globally bounded base derivatives, their x+(T-t)v chain factors are bounded on [0,T], and their physical shells lie in |w|>=r_N, a finite nu-measure set. Time-dependent shell boundaries do not depend on the base variables, so they create no base-derivative term. No uniform bound in N is asserted.

N10 supplies Borel A_N in one fixed interval [-R_0,R_0], |A_N| tending to zero, such that the actual ORIGINAL b_N law from the fixed initial density has

\[
 \mathbb P_{b_N}(X_T\in A_N)\ge\tfrac12.            \tag{TSO2.3}
\]

For each fixed N this is a constant-small-jump process with a finite shell perturbation. The next section transfers it to the different, fixed dyadic custom baseline a0(v).

## TSO3 -- A cutoff-uniform-in-time coupling for each fixed smooth shell kernel

Fix N and 0<delta<r_N. Construct two laws with the same initial state. Between proposed jumps of magnitude at least delta, evolve their velocities respectively by the generators

\[
 c_N^0 L_{<\delta},\qquad a_0(v)L_{<\delta},
                                                               \tag{TSO3.1}
\]

where L_<delta is the symmetric compensated truncated-stable generator. The second process is constructed by the bounded positive time change of the truncated-stable Levy process; no continuity of a0 is required. The first is the constant-clock version. Use independent small-jump drivers, conditional on the current pair of states, between successive proposal times. Both have exact kinetic transport.

Use one common independent Poisson proposal process with physical-time density Lambda 1_(|w|>=delta) nu(dw) dt and uniform marks. Each member accepts a proposal w when its common uniform mark is at most b_N(t,X,V,w)/Lambda, evaluated at its own predictable state. This proposal rate is finite for each delta. The first law is exactly the original b_N law because b_N=c_N^0 below delta. The second has coefficient

\[
 b_{N,\delta}=a_0(v)\ (|w|<\delta),\qquad
 b_{N,\delta}=b_N\ (|w|\ge\delta).                  \tag{TSO3.2}
\]

The exact identification of this second law with the TFR law is proved in TSO4.

Let S be the first differing acceptance decision. Before S all accepted large jumps agree. The velocity difference therefore equals the difference of the two small-jump martingales. Stop those martingales at S before including the differing large jump. Their expected brackets are each at most C Lambda T delta^(2-sigma). Doob's inequality, with a factor for their difference, gives

\[
 \mathbb E\sup_{t\le T\wedge S}
       |M_t^{(1)}-M_t^{(2)}|^2\le C\delta^{2-\sigma}.
                                                               \tag{TSO3.3}
\]

The small martingales have no jump at the independent finite proposal instants almost surely; stopping there is harmless. On the pre-mismatch interval,

\[
 |\Delta X_t|\le T\sup_{q\le t}|\Delta V_q|.
\]

The mismatch intensity is the integral of the absolute coefficient difference at the two current states. Although the total proposal rate diverges as delta decreases, its STATE-DEPENDENT mismatch part is bounded by TSO2.2, independently of delta. The compensator identity and Cauchy--Schwarz therefore give

\[
 \mathbb P(S\le T)
 \le L_N\mathbb E\int_0^{T\wedge S}
                  (|\Delta X_t|+|\Delta V_t|)dt
 \le C_N\delta^{1-\sigma/2}.                       \tag{TSO3.4}
\]

In particular for every fixed epsilon>0,

\[
 \mathbb P\!\left\{
   \sup_{t\le T}(|\Delta X_t|+|\Delta V_t|)>\epsilon\right\}
 \le C_N\delta^{1-\sigma/2}
             +C\epsilon^{-2}\delta^{2-\sigma}
 \longrightarrow0.                                \tag{TSO3.5}
\]

Here the estimate outside the event S>T uses its probability only; no post-mismatch difference estimate is claimed. Thus for each FIXED N the original and custom-cutoff paths can be coupled to converge uniformly in probability. Constants depending on N cause no problem because delta will be chosen after N.

## TSO4 -- Exact law identification by a finite-rate likelihood

The full kinetic baseline with coefficient a0(v) at every increment has a unique law: inverse positive time change transforms its velocity martingale problem into the symmetric stable Levy problem, and X is its time integral. This is the baseline used in TFR1. Since lambda/2<=a0<=lambda, both clocks are finite and strictly increasing on bounded intervals.

For fixed N,delta the TFR process and the second process of TSO3 solve the SAME martingale problem with coefficient b_(N,delta). To see uniqueness without imposing an unproved Feller-core condition, take any such law P. On |w|>=delta set

\[
 q(t,x,v,w)=\frac{a_0(v)}{b_N(t,x,v,w)}.
\]

It lies in [lambda/(2Lambda),1]. Tilt its finitely many large jumps by

\[
 Z_T=\exp\!\left(\int_0^T\int_{|w|\ge\delta}
                 [b_N(t,X_{t-},V_{t-},w)-a_0(V_{t-})]
                                      \nu(dw)dt\right)
       \prod_{t\le T:\,|\Delta V_t|\ge\delta}
                 q(t,X_{t-},V_{t-},\Delta V_t).      \tag{TSO4.1}
\]

This is the ordinary finite-rate jump exponential. Its local martingale identity follows by the compensated jump-product formula. It is bounded above by exp(C_delta T), because every factor q is at most one, so localization and dominated convergence make it a true mean-one martingale. Under Q=Z_T P the large-jump density is a0(v) nu and the unchanged small-jump density is already a0(v) nu. The finite-annulus drift correction vanishes by increment-evenness; with canonical compensation at |w|<1 there is no assumption of an absolutely integrable first moment at infinity. Hence Q is exactly the unique full a0 baseline law.

The factor Z_T is a strictly positive measurable functional of the coordinate path and the fixed coefficient. Therefore P=(1/Z_T)Q is uniquely determined as well. The same argument works conditional on every deterministic initial state and then for the fixed initial mixture. It identifies the alternative construction with the exact TFR law. It uses finite large-jump rates at each fixed delta, never a likelihood ratio between different infinite small-jump measures.

## TSO5 -- Compact open receiving sets, fixed killing box and time freezing

The upper ellipticity bound and increment-evenness imply the uniform maximal moment estimate

\[
 \mathbb E\sup_{t\le T}(|X_t|^p+|V_t|^p)\le C_p,
 \qquad 0<p<\min(1,\sigma),                         \tag{TSO5.1}
\]

for all original b_N laws from the fixed compact initial distribution. For completeness split velocity jumps at magnitude one. The small-jump martingale has uniformly bounded expected quadratic variation, so Doob and Jensen bound its p-th maximal moment. The expected sum of p-th powers of larger jumps is at most Lambda T integral_(|w|>1)|w|^p nu(dw), which is finite. Subadditivity for p<=1 and X=X0+integral V give TSO5.1. No first moment when sigma<=1 is used.

Choose R>R_0+2, also containing the initial box with a margin, so large that every original law has probability at most 1/16 of leaving the smaller box D_(R-1) before T. This R is independent of N. Inner regularity of the terminal probability measure gives a compact F_N contained in A_N with

\[
 \mathbb P_{b_N}(X_T\in F_N)\ge7/16.
\]

Choose a bounded open finite union of intervals U_N containing F_N, inside [-R_0-1,R_0+1], with |U_N|<=|A_N|+1/N. Compactness gives a positive distance eta_N from F_N to the complement of U_N. Thus

\[
 \mathbb P_{b_N}\{X_T\in F_N,\ \tau_{D_{R-1}}>T\}
   \ge3/8.                                         \tag{TSO5.2}
\]

Use TSO3.5 to choose delta_N<r_N so that the probability of path difference greater than min(eta_N/2,1/2) is at most 1/16. The actual custom law then satisfies

\[
 \mathbb P_{b_{N,\delta_N}}
       \{X_T\in U_N,\ \tau_{D_R}>T\}\ge5/16.        \tag{TSO5.3}
\]

Now fix THIS N and THIS delta_N. Apply the dyadic physical-time averaging TFR3 to b_N. It produces finitely many autonomous time pieces b_N^(m), with the SAME small baseline a0(v), whose stopped path laws converge in total variation to b_(N,delta_N). Choose m=m_N large enough that the killed terminal event in TSO5.3 changes by at most 1/16. Put k_N=b_N^(m_N). This proves TSO1.2. TFR3 applies from each deterministic initial state; averaging over the fixed compact initial density preserves convergence by bounded convergence. The stopped coupling also preserves the exit flag, so the killed terminal event is a bounded measurable stopped-path functional.

The order of choices is important: first the shell index N and compact receiving set, then delta_N for small-jump coupling, and only then the finite time-freezing index m_N. No convergence uniform in N or in delta is asserted or needed.

## TSO6 -- Limitation

This result obstructs a uniform bound at ONE deterministic terminal time for arbitrary finite autonomous switching with unbounded piece count. It is compatible with APOD's single-phase occupation theorem, the number-dependent finite-switch Holder theorem, and the packed countable-switch theorem. The terminal concentration may occupy a time layer shrinking to zero. UTA asks for projected occupation integrated in physical time, and remains unproved and unrefuted. Neither TSO1.2 nor forward receiving-variable concentration refutes the target's backward starting-variable Holder regularity.
