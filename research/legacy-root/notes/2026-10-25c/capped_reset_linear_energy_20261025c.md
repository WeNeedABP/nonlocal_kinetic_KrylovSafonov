# Likelihood-capped resets: an actual law with linear near-extremal energy

Date: 2026-10-25. Author: /root/solution_overlap.
Status: complete auxiliary proof, author checked; independent review requested.
The unrestricted target remains unresolved. This result strengthens the finite-reset
interface, and does not assert positive projected overlap.

## CLR0. Scope and source interfaces

Use the actual original law P and bounded-test Dynkin interface in
finite_reset_extremal_control_20261025b.md (FRE). Up to a stopping time
tau <= T, its backward spacetime generator satisfies

    G_P f = b,     |b| <= eta,     0 <= f <= 1.

The original velocity jump density K has the stated upper/lower stable bounds,
and all receiving representatives and exit-jump Dynkin formulas are the actual
ones specified in ESO/FRE. Let j >= 0 be a predictable finite-rate added
velocity-jump density with

    integral j dw <= J,        0 <= j <= A K,       A,J < infinity.

The added density may depend on the past. Disable it after tau. The modification
does not delete or freeze any original jump. Its full, uncapped law is Q.
For A=0 the laws agree; below suppose A>0.

The likelihood process, on the original P path space, is

    R_t = exp{ integral_(0,t] log(1+a) dN
                        - integral_0^t integral j dw dr },  a=j/K.

It is a positive mean-one martingale. This source-defined likelihood is the
same measurable path functional under P and Q; it does not denote a different
recomputed density after a cap has been reached. For all p>1,

    E_P R_T^p <= exp{J T F_p(A)/A} =: M_p,
    F_p(A)=(1+A)^p-1-pA.                         (CLR0.1)

In particular M_2=exp(AJT). For completeness, the jump product formula gives
drift R_-^p integral K[(1+a)^p-1-pa]dw. The function
F_p(a) is convex, nonnegative, and vanishes at zero, so F_p(a)/a is
nondecreasing. Hence the drift is at most J F_p(A)R_-^p/A.
Localization, Gronwall, and uniform integrability give (CLR0.1).
The finite-rate bound also makes sum a over actual jumps finite a.s. under P.
All statements can first be verified on the explicit actual approximants.

## CLR1. Cap the likelihood by disabling only the added mechanism

Fix C>1 and define the stopping time

    sigma_C = inf{t in [0,T] : R_t >= C},

with value infinity if the set is empty. Let

    R^C_t = R_(t wedge sigma_C),       dQ^C = R^C_T dP.

Then Q^C is an actual law with predictable jump density

    K + 1_{t <= sigma_C} j.                      (CLR1.1)

After sigma_C it continues with the original K, rather than being killed.
The cap record is included in the state when a Markov description is desired.
The indicator includes a possible threshold-crossing jump and is predictable
(the adapted process t -> 1_{t<=sigma_C} is left-continuous).
No arbitrary raw infinite-activity existence assertion is needed: stopped
change of measure or the existing explicit interlacing construction gives this
history-dependent finite addition.

Every upward jump of R has multiplier 1+a <= 1+A. Between jumps its continuous
finite-variation component is nonincreasing. The likelihood has finite total
jump variation locally after localization, because sum a is finite. Thus at a
first continuous or accumulation crossing its value is C; at a jump crossing
it is at most (1+A)C. Consequently

    0 < R^C_t <= B := (1+A)C,       E_P R^C_t=1.  (CLR1.2)

The boundedness gives the mean-one statement by optional stopping without an
unproved uniform-integrability limit. In particular, for every bounded
nonnegative F_T-measurable path variable H,

    E_(Q^C) H <= B E_P H.                        (CLR1.3)

This is a linear comparison. Unlike a terminal truncation of R_T, Q^C is a
probability law with the explicit predictable generator (CLR1.1), so Dynkin and
the favorable sign of an added jump mechanism remain available.

## CLR2. Quantitative agreement with the full reset law

Let G={sigma_C>T}. On G, the two path densities R_T and R^C_T are identical.
Moreover, martingale optional sampling gives

    Q(sigma_C<=T)=E_P[R_(sigma_C); sigma_C<=T]
                =Q^C(sigma_C<=T).

For any p>1, R_(sigma_C)>=C on this event and conditional Jensen for R_T^p
therefore give

    Q(sigma_C<=T)=Q^C(sigma_C<=T)
       <= C^(1-p) E_P R_(T wedge sigma_C)^p
       <= C^(1-p) M_p =: zeta_p(C).              (CLR2.1)

Use the minimum of this expression and 1. The laws share exactly their path
submeasure restricted to G, of mass at least 1-zeta_p(C). Thus their path total
variation distance, in the convention sup_E|Q(E)-Q^C(E)|, is at most zeta_p(C).
In particular the elementary p=2 choice is

    zeta_2(C)=exp(AJT)/C.                        (CLR2.2)

This is cutoff-uniform and retains the full original dynamics after the cap.
The stronger moments in CLR0.1 may be optimized, but are not needed below.

Let nu_i^Q and nu_i^C be the projected spacetime occupation measures up to
a pathwise common tau_i<=T, for two starts i=0,1 with the same numerical
bounds A,J,T,C. The starts and their predictable added rules may differ.
The path submeasure G for start i induces a measure gamma_i <= nu_i^Q,nu_i^C
with

    (nu_i^Q-gamma_i)(whole space) <= T zeta_p(C).

Removing measures of masses a_0,a_1 can decrease common mass by at most
a_0+a_1. Therefore

    ||nu_0^C wedge nu_1^C||
       >= ||nu_0^Q wedge nu_1^Q|| - 2T zeta_p(C). (CLR2.3)

This sharper one-sided estimate uses the shared good-path submeasures; it is
not obtained by silently identifying signed-variation conventions.

## CLR3. Linear near-extremal gaps and the exact energy estimates

Suppose the start is high, f(Z_0)>=1-epsilon, or low, f(Z_0)<=epsilon.
Set

    d = epsilon + eta T,         delta_C = min(1,B d).

For every bounded stopping time theta<=T, the original stopped Dynkin formula
and nonnegativity give E_P[1-f(Z_(theta wedge tau))]<=d in the high case,
and E_P f(Z_(theta wedge tau))<=d in the low case. Applying CLR1.3 gives

    E_(Q^C)[1-f(Z_(theta wedge tau))] <= delta_C  (high),
    E_(Q^C) f(Z_(theta wedge tau))   <= delta_C  (low). (CLR3.1)

In particular this controls the terminal tau value, not merely deterministic
pre-exit slices. Put j_C=1_{t<=sigma_C}j and
J_C f=integral[f(v+w)-f(v)]j_C dw. Since j_C>=0 and its rate is at most J,

    (J_C f)^+ <= J(1-f)       in the high calculation,
    (J_C f)^- <= J f          in the low calculation.

Stopped Dynkin under Q^C and CLR3.1 yield, in either case,

    E_(Q^C) integral_0^tau |J_C f| dr
       <= (2JT+1)delta_C + eta T.               (CLR3.2)

For example, in the high case the positive part costs at most JT delta_C.
The negative part is at most that amount plus
f(Z_0)-E f(Z_tau)+eta T <= delta_C+eta T.
The low case reverses the two signs.

The squared-test identity under the actual capped law reads

    G_(Q^C)(f^2) = 2f(b+J_C f) + Gamma_C f,
    Gamma_C f = integral |f(v+w)-f(v)|^2(K+j_C)dw.

It follows, exactly as in FRE but now with the linear gap delta_C, that

    E_(Q^C) integral_0^tau Gamma_C f dr
       <= 2epsilon+4eta T+2(2JT+1)delta_C       (high), (CLR3.3)

    E_(Q^C) integral_0^tau Gamma_C f dr
       <= 4eta T+(4JT+3)delta_C                (low).  (CLR3.4)

The Dynkin interface under Q^C follows either from the bounded stopped
likelihood or directly from its finite added rate; localize the square
identity and pass the nonnegative energy by monotone convergence. No second
moment of the energy itself is assumed. For fixed A,J,T,C, all displayed gaps
and energies are O(epsilon+eta T).

## CLR4. Consequence for the unresolved overlap route

The original lower stable bound is retained under Q^C. Applying ESO3--4 to
( CLR3.1 ) and the energy bounds gives

    ||nu_high^C wedge nu_low^C||
       <= C_0 [epsilon+eta T+(1+T+JT)delta_C],   (CLR4.1)

where C_0 depends only on the specified lower kernel bound and source/receiving
velocity geometry. This statement needs no projected receiving density.

If a future theorem proves full-reset overlap
||nu_high^Q wedge nu_low^Q||>=c_*>0 for structural reset parameters, choose
C so that 2T exp(AJT)/C <= c_*/2. Then CLR2.3 and CLR4.1 yield

    c_*/2 <= C_0[1+(1+T+JT)(1+A)C]
                         (epsilon+eta T).       (CLR4.2)

Thus sufficiently near opposite extrema are excluded with a linear error
under an actual capped modification. The positive full-reset overlap premise
is still unproved; the cap does not create it. This result improves the
finite-reset comparison interface and preserves its precise mathematical gap.

## Relation to the saved work

FRE already supplies the actual finite-addition law, the favorable reset sign,
and small energy through a square-root likelihood bound. FR1--5 in
refreshment_probe.md give square-moment and entropy transfer of label mixing.
CLR adds the bounded-likelihood **actual predictable law**, quantitative
good-path agreement, and the resulting linear near-extremal energy. It does
not claim a new full-class occupation theorem or a coefficient-continuity
estimate. All original state dependence and all residual small jumps remain.

