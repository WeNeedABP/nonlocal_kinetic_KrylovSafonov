# Restart the shell comparison from an arbitrary past with phase entropy

Date: 2026-10-30. Author: `/root/fixed_cutoff`.
Root independently proposed the same phase-density restart refinement.
Status: complete auxiliary lemma; independent audit requested.

Inputs: GQA, `cutoff_scalar_gram_quadratic_action.md`,
`ae9105d05414ada52e2324c29c989b9ae4b5a1a8`; SJO,
`cutoff_small_shell_joint_occupation_response.md`,
`ca310024bb28c5d9029029d5f69f7c8c61813722`.

The additional scope is the incoming history: it can be arbitrarily
non-scalar, and no path likelihood or path entropy for that history is
required. The FUTURE row still differs from scalar only at small marks,
on a short horizon with bounded quadratic action. This is not a comparison
over a simultaneously non-scalar background at other marks.

## PER1. One-dimensional quantitative statement

Let d=1, p=1+sigma, H=delta^sigma, and J=[a,a+L H]. Retain an arbitrary
past filtration F_a under a given actual kinetic law P. On J suppose
its even stable row equals a0 at |w|>delta and has pathwise quadratic
action at most A. No assumption is made on the row before a.

Assume the incoming PHASE distribution mu_a has density f relative to
a probability q(x,v)dx dv satisfying

    ||q||_infinity<=Q<infinity,
    D=integral f log f q dx dv<infinity.                  (PER1.1)

Let P_sc be the law that retains exactly the same initial history F_a
and appends fresh scalar a0-stable velocity noise on J. Let m and m_sc
be their joint (t,x) occupation measures on J. Then, for every R>1 and
every Borel spatial K of finite Lebesgue measure,

    H^(-1)||m-m_sc||_(TV(J x K))
       <=C_(sigma,a0,L) |K|^(1/2)
                    sqrt(R Q) sqrt(exp(A)-1) sqrt(delta)
                         +2L [D+log 2]/log R.            (PER1.2)

For example R=delta^(-1/2), when delta<1, gives

    H^(-1)||m-m_sc||_(TV(J x K))
       <=C |K|^(1/2) sqrt(Q) sqrt(exp(A)-1) delta^(1/4)
                              +4L[D+log 2]/log(1/delta). (PER1.3)

Thus uniformly bounded incoming phase entropy, bounded reference density,
and bounded future action imply a vanishing normalized occupation
response as delta tends to zero. The past law itself need not have any
finite action relative to the scalar process.

## PER2. Good incoming phase and the exact reference

Let G={f(X_a,V_a)<=R}, an F_a-measurable event, and m_G=P(G). On G the
unnormalized incoming phase density is bounded by RQ. Keep the FULL
conditional past on this event, rather than replacing it by a phase
Markov kernel. The conditional actual future still has the displayed
stable characteristics and action bound A.

Apply GQA's inverse likelihood to this actual future, conditionally on
the retained F_a data. It leaves the past unchanged and makes the future
velocity increments scalar and fresh relative to that past. Consequently
the resulting reference on G is exactly the restriction of P_sc to G.
No phase Markov uniqueness or position strong Markov assertion is used.

The scalar kinetic phase evolution preserves an L-infinity density
bound: free transport has determinant one, and its additive stable phase
increments act by convolution after that transport. Therefore the
unnormalized reference phase density on G is at most RQ throughout J.

The conditional likelihood square estimate, integrated over G, gives
expected difference bracket at most m_G[exp(A)-1]. Insert these two
facts into SJO2's occupation martingale duality and its EXACT
short-horizon resolvent energy SJO3. The unnormalized good-prior
occupation difference has an L2 density of norm at most

    C sqrt(m_G RQ) sqrt(exp(A)-1) delta^(p/2)
       <=C sqrt(RQ) sqrt(exp(A)-1) delta^(p/2).           (PER2.1)

Cauchy--Schwarz on J x K and H=delta^sigma give the first term in
(PER1.2).

The good prior is selected before the future comparison. A truncation
chosen from future path data would not supply the same conditional
likelihood identity without an additional argument.

## PER3. Bad prior and phase entropy

Both P and P_sc give G^c the same probability, since their retained
initial histories agree. Its occupation difference is bounded in total
variation by 2L H P(G^c).

Under the reference q, the event {f>R} has probability at most 1/R.
Binary relative entropy therefore yields

    P(G^c)<= [D+log 2]/log R.                            (PER3.1)

This is the same elementary inequality as CWA1.5. Combining it with
(PER2.1) proves (PER1.2). The estimate uses incoming PHASE entropy,
which can be much smaller than the relative entropy of its full past
path. There is no exponential penalty in that phase entropy.

## PER4. Density-tail version and exact remaining gate

More generally, suppose the incoming phase law has an ordinary density
p_a, without assuming an entropy bound. Choose G={p_a(X_a,V_a)<=R}.
The same argument gives

    H^(-1)||m-m_sc||_(TV(J x K))
       <=C |K|^(1/2) sqrt(R) sqrt(exp(A)-1) sqrt(delta)
                         +2L integral_(p_a>R) p_a dx dv. (PER4.1)

Thus any uniformly integrable family of incoming phase densities gives
a uniform normalized comparison, by first fixing R large and then
letting delta tend to zero. In particular the joint phase entropy from
CWA can provide such a restart at times where its density information
is retained. A time-averaged bound alone does not identify every
prescribed restart time; selecting a time must retain the needed
conditional-law and future action hypotheses.

The actual unrestricted sharp-law problem can have singular incoming
phase occupation and infinite small-mark quadratic action. Neither
incoming phase uniform integrability nor the finite future action of
PER1 has been established there. This lemma repairs the past-history
interface exactly under its stated assumptions; it does not remove
those two unresolved requirements.
