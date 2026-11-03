# Independent reconstruction of the Huber internal-energy reduction

Date: 3 November 2026. Auditor: `/root/communication`.
Source: `defect_huber_internal_energy_and_subcritical_residual.md` (HIE),
frozen blob `6f02ad745a80af6b61b2c5ac34e8424f0873ec66`.
Inherited input read completely:
`../../sharp_profile_relaxed_martingale_realization_20261027a.md`,
blob `24bf43568433987c8b6f000bae1ca60d227d8b25`.
Verdict: **NO_GAP_FOUND in HIE's exact stopped energy estimate and
the stated sigma<1 residual reduction.**

This reconstruction was independent of the Huber/cutoff proposal
and its derivation. It verifies the stronger inherited input before
using it. It does not pay the final coarse continuation-error term.

## 1. Exact inherited data

MRP1.3 is an L1 initial wrong-color bound, not merely an L2 bound.
MRP1.5 and MRP6 provide the globally clipped deterministic color c,
its exact same-time modulus, and an actual decomposition with a
square-integrable martingale and continuous predictable finite-
variation source. The expected source variation is O(alpha).
The continuity follows from the physical dt jump compensator plus
the continuous local-time terms in the convex decompositions.

Both c and 1-c lie in [0,1]. Conditioning on either retained initial
label of fixed positive mass preserves the O(alpha) initial mean and
source budgets. The unbounded/unclipped profile is not being treated
as nonnegative. Thus the exact input m+S=O(alpha) in HIE3 is supplied
by the cited MRP version, and is stronger than generic L2 fidelity.
MRP's spatial reflection changes its transport convention to X'=V
without altering any of these budgets.

## 2. Genuine stopping and the Huber calculation

For tau equal to the first actual C>=epsilon time capped at T,
optional stopping gives EC_tau<=m+S. This includes initial exits
and the true post-jump value at an exit. Hence the probability of
a level hit before T is at most (m+S)/epsilon.

The convex C1 Huber potential has derivative between zero and
2epsilon and satisfies 0<=Q_epsilon(r)<=2epsilon r on r>=0.
In its stopped semimartingale formula every jump and continuous
martingale correction is nonnegative. When source and receiver
both belong to [0,epsilon], the jump correction is exactly
(Delta C)^2. Consequently the internal jump sum is at most

    E Q(C_tau)-E Q(C_0)-E integral Q'(C_-)dA
       <=2epsilon(m+S)+2epsilon S
       =2epsilon m+4epsilon S.

The bounded derivative makes the martingale expectation zero and
pays the signed continuous source. Convex smoothing/localization
followed by Fatou justifies this calculation with the stated C1
potential. The continuous martingale bracket is retained as a
nonnegative term; it is not incorrectly assumed absent.

The actual jumps of C are its literal deterministic field increments
at physical velocity jumps. Compensation therefore gives HIE7 with
the receiver condition C'<=epsilon, including a receiver exactly at
epsilon. The predictable pre-alive indicator includes the first
exiting jump, and an initial exit contributes no physical jump.

## 3. The separate overshoot budget

Before tau there can be at most one physical jump with receiver
C'>epsilon, namely the actual exit jump. Compensating its receiving
value gives exactly the equality in HIE8. Its expectation is at
most EC_tau<=m+S. This calculation uses the TRUE receiving overshoot,
not the source value. Continuous exits are handled by the probability
bound, and the continuous source has no additional jump product.

These two estimates together justify the internal/exit split of every
coarse marked response. The splitting is done on the first increment
after invoking evenness on the symmetric finite mark set, so no
unjustified receiving-coefficient symmetry is used.

## 4. Coarse response bound

On the jth age band, |I_j|=h_j and the cutoff is
r_j=rho h_j^(1/sigma). Therefore

    sum_j |I_j| integral_(|w|>=r_j) (k-a)^2/k dnu
                                              <=C J rho^(-sigma).

Cauchy--Schwarz against the internal energy gives the first term in
HIE10. On the exit receiving set the alive source is at most epsilon,
so |Delta C|=C'-C<=C'. Ellipticity bounds |k-a| by a structural
multiple of k, and HIE8 gives the second term. Thus the proof even
bounds the integral of the absolute first-increment response after
the stated split. It does not borrow a signed cancellation.

For J=O(1/alpha) and m+S=O(alpha), the first term has size
rho^(-sigma/2)sqrt(epsilon). This is a real improvement over the
coarse square-root-of-J times total-energy estimate, and it uses
precisely the stronger nonnegative L1/BV input above.

## 5. Full defect decomposition and terminal faces

I also checked MAD's reference Hessian estimate and the previously
audited PSC terminal interface used here. The clipped terminal payoff
is bounded and has the exact alpha modulus, so its lack of a classical
derivative causes no change to those additive smoothing and terminal
limit arguments.

The decomposition is exactly

    full response of u
       =coarse response of (u-c)
          +coarse response of c + fine response of u

before the genuine stop and before T-delta_alpha. The fine reference
test costs C J rho^(2-sigma) by its actual Hessian bound. The signed
future after a true early exit is a conditional payoff difference
of magnitude at most one. The surviving terminal interval costs
C delta_alpha^(alpha/sigma) by PSC's signed conditional increment
argument. No original future is replaced after an exit.

The age bands cover [0,T-T2^(-J)] exactly up to endpoints, so their
retained-time face is the stated delta_alpha. For all sufficiently
small alpha it lies in the terminal-tail range required by PSC.

## 6. Exponents and remaining scope

For beta=2/(3-sigma), epsilon=rho=alpha^beta and 0<sigma<1,
the three exponents are exactly

    1-beta = beta(1-sigma)/2 = beta(2-sigma)-1
           =(1-sigma)/(3-sigma)>0.

The remaining O(alpha) terms are smaller. The fixed choice
J=ceil(L/(alpha log 2)) yields the terminal tolerance
C exp(-L/sigma), with its fixed T factor absorbed in the constant.
This proves HIE14. Opposite original terminal means differ by one
up to O(alpha), while additive overlap limits the reference difference
by 1-m; hence the correct residual orientation is R_1-R_0 in HIE15.

For general epsilon=alpha^p and rho=alpha^q the three strict
conditions are p<1, p>q sigma and q(2-sigma)>1. They are simultaneously
feasible exactly for sigma<1. This establishes only the boundary of
these cutoff estimates, as the source correctly states.

The surviving coarse response of the SAME additive continuation
minus the original clipped color remains unbounded by this argument.
The receipt does not identify those fields or their occupations,
extend the subcritical diagonal estimate to sigma>=1, or claim
resolution of the original regularity target.
