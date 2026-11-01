# The source-rate martingale pays the terminal-Doob state operators

Date: 2026-11-01. Author: `/root/stable_diagnostic/audit_entropy`.
Status: actual-law fixed-moving-lag state-operator bound; independent audit
requested. This pays state/Doob covariance terms, not physical spatial
transport, clock heat terms, or a strict entropy coefficient.

## TSO1. One actual labeled law and its terminal weights

Use PRV/RSG's fresh disjoint A, B and REST categories on one original adapted
physical/control law. Retain ONE full B time/q clock C on a fixed horizon
[0,T], with physical B marks unrevealed. The original control and accepted
A-source rule are invariant under B/REST reclassification. Remaining
compensators survive the conditioning. Assume the finite-upper-q reduction
used in DBP/RCC, in particular

    integral |w|^2 K_s(w)dw<=C_2,

and the rationally moderated second-moment bound needed in RCC1. These are
bounds for the actual remaining rows, not an unrestricted stable-tail moment.
Let the finite A channel have bounded rate and compact marks, or the same
finite moderated mark moments used in RAC. Its accepted birth rate B_u is
bounded by a_max and does not depend on a subsequently chosen terminal t.

For current s< t, let alpha_s^t and beta_s^t be the old/recent terminal Doob
weights. With one A counting flag W, their exact forms are

    alpha_s^t=2-exp(-lambda_A(t-s)/2)W_s,
    beta_s^t=exp(-(t-s)/h)Z_h(s)+R_s^{t,C}.

The full conditional A count still has its deterministic intensity, so the
old formula remains valid under C. The future potential R is the conditional
expected discounted A-birth reward of PRV. Its bound is

    0<=R_s^{t,C}<=a_max(1-exp(-(t-s)/h)).

The cap h beta<=alpha is inherited from the terminal physical weights.
Several finite A channels are handled by their finite sum of bounded old
flags and source rates, with changed structural constants.

At a REST jump, W and Z_h have no birth jump, hence

    alpha_post=alpha_pre,
    beta_post=beta_pre+Delta R_s^{t,C}.              (TSO1)

This is an identity on actual jump histories, not a state-only Markov value
formula. Continuous martingale parts of terminal weights, if present through
hidden controls, have no continuous quadratic covariation with the pure-jump
physical velocity or the finite-variation position.

## TSO2. Exact postweight state operator

Let O_(s,t,C) be the common incoming observation: fixed rational velocity
noise, positive spatial base blur, and any rest-B-clock Gaussian observation
used by the terminal construction. At a REST or A event that kernel is the
same before and after the physical jump, since neither category is B.
Write m,n for the corresponding terminal-Doob pair, r=n/m, and psi as in REG.

For any fixed-terminal test phi, the product formula for the Doob weight and
physical state has its REST state term

    E sum_REST beta_post
           [O*phi(Z_post)-O*phi(Z_pre)].             (TSO2)

The pure weight martingale term has zero expectation. By TSO1, this is the
sum of the predictable beta_pre state operator and the actual jump-covariance
term with Delta R. The old weight has only its predictable operator on REST.
Thus the regularized entropy REST contribution decomposes exactly into

    C_REST=C_pred+C_corr,
    C_corr=E sum_REST Delta R_s^{t,C}
       Delta[O*log(1+r)](Z_s).                      (TSO3)

For a time-integrated expression, the sum is over that physical-time band
and the terminal t in its test is held fixed across each displayed jump.
The conditional optional jump expression is intentional: Delta R is not
assumed to be a deterministic function of the current physical mark.

At ordinary current times the terminal population weights equal their
predictable versions dt dP-almost everywhere. The REST row is even and is
bounded by the same upper-q row. Therefore RCC1, applied componentwise before
history mixing, gives

    |C_pred(s,t;C)|<=C_R N_t(C),                     (TSO4)

where N_t(C) is the recent terminal mass. This bound includes the old test
log(1+r)-r and does not introduce a ratio-cap logarithm.

## TSO3. The ONE Hilbert martingale pays every moving terminal

Use the source-rate Hilbert martingale of PRV6,

    M_s=E[B_. | original/A history through s, C]
        in H=L2([0,T],du),
    E sum_(s<=T)||Delta M_s||_H^2<=a_max^2 T.

The joint H-valued versions give, at actual REST jumps,

    Delta R_s^{s+ell,C}
       =integral_s^(s+ell) h^(-1)exp(-(s+ell-u)/h)Delta M_s(u)du.

Cauchy--Schwarz uses the exact kernel norm

    k_(ell,h)=(1-exp(-2ell/h))/(2h),

so

    E sum_(REST s<=T-ell)|Delta R_s^{s+ell,C}|^2
                                  <=k_(ell,h) a_max^2 T.     (TSO5)

This is the essential fixed-moving-lag point: it uses one source process and
one Hilbert martingale, rather than a different bounded martingale for each
terminal and an unjustified restriction to a time diagonal.

Rational observation gives |grad_v log(1+r)|<=C_R. Its pullback through a
common convolution has the same bound. Hence at each physical velocity jump

    |Delta[O*log(1+r)]|<=C_R|w|.

The actual upper-q row and compensation give
E sum_REST |w|^2<=C_2 T, even with C retained before the final average.
Cauchy--Schwarz on the ACTUAL REST jump measure now proves

    integral_0^(T-ell) |C_corr(s,s+ell)| ds
       <=C_R a_max T sqrt(k_(ell,h))
       <=C_R a_max T sqrt(min(ell/h^2,1/h)).          (TSO6)

Here absolute value can be interpreted as total variation of the integrated
signed state-operator measure; the stronger expected sum of absolute jump
contributions satisfies the same bound. No spatial derivative or inverse
Gaussian covariance occurs. If needed, finite physical annuli first make
all sums elementary, and the nonnegative square bounds justify exhaustion.

## TSO4. Finite A state terms keep their exact postweight

At an A event, with eta=exp(-(t-s)/h),

    beta_post=eta Z_h(s-)+R_after+eta b_s/h,
    alpha_post=2-exp(-lambda_A(t-s)/2)W_(s-)/2.

The first recent component is predictable; E Z_h(s-)<=a_max under the same
clock convention. The future remainder has its pointwise bound
R_after<=a_max(1-eta), even when correlated with the mark. The current birth
is retained with its exact eta/h factor. Rational test Lipschitz bounds and
the finite A first moment therefore bound the recent state term by
C_R[1+eta/h]. For the old term, alpha_post is predictable with respect to the
physical A mark, is comparable to alpha_pre, and rational moderation bounds
its incoming/outgoing observed densities by a fixed multiple of m. Pairing
log(1+r)-r then costs C_R(1+N_t), or C_R after the bounded terminal mass.
Consequently

    |C_A(s,t)|<=C_R[1+exp(-(t-s)/h)/h].              (TSO7)

This is the actual postweight operator, not the sum of a predictable operator
and a discarded correlated birth term. It is the regularized-entropy version
of RAC2 with the same finite mark hypotheses.

## TSO5. Combined payment and precise limit

Since N_t(C)<=a_max, TSO4, TSO6 and TSO7 give

    integral_0^(T-ell) |C_state(s,s+ell)| ds
       <=C_R T [1+exp(-ell/h)/h
                         +sqrt(min(ell/h^2,1/h))].  (TSO8)

C_state here means the UNSCHEDULED REST state contribution and finite A state
contribution only. Scheduled B event/clock changes, the bare incoming Palm
prior defect, and observation covariance changes are separate terms in the
terminal entropy identity; PRV and the appropriate heat identities pay them
separately. They must not be counted again as part of TSO8.

For h<=1 the right side is O_R(T/h), uniformly in positive spatial blur and
in ell. The correlated REST term alone tends to zero as ell->0 at fixed h.
The remaining A birth term has its legitimate 1/h scale. Thus no generic
uncertain J_state/A_state remainder is needed for these particular operators
on the stated retained-clock construction.

The physical transport current with grad_x log(1+r) remains outside this
calculation. No strict entropy coefficient, zero-spatial-blur current bound,
or full target resolution follows from TSO8 by itself.

## TSO6. Scheduled B state transport uses the impending-clock martingale

The scheduled B STATE term can be paid too, while keeping its incoming
Palm-prior and observation changes separate. This extension uses exactly
TTH2's decomposition, on the RSG retained-category convention. Fix a
candidate current atom (s,q), write C0 for the full clock without that atom,
and Cplus=C0+{(s,q)}. Use the common observation O that contains the rest
clock and excludes the current q observation. Let

    M0=(m0,n0),  tilde Mq=(m0,n0+e_q)

be the no-extra-atom incoming pair and the incoming pair conditional on
Cplus, respectively. The old incoming law and old weight coincide; PRV4's
incoming-law calculation verifies this on the joint Palm sigma fields.
Only the future recent value changes. In particular

    |e_q|<=K_ell rho0,  K_ell=a_max(1-exp(-ell/h)),
    rho0<=m0,

after O, since the two future values belong to [0,K_ell]. Here rho0 is the
observed unweighted incoming law. The actual postweighted endpoint pair
with the current observation removed is Mqplus. The state contribution is
exactly

    Jq_state=DH(M0)[Mqplus-tilde Mq].                (TSO9)

It is important that the derivative is at M0, not at tilde Mq. Define its
tests phi_n=log(1+n0/m0) and
phi_m=log(1+n0/m0)-n0/m0, pulled back through O.

Conditionally on Cplus and the incoming physical/A history, the physical
B mark has its deterministic even Qq law. This is the marked-current
version of RSG: retaining future time/q points does not reveal the current
physical mark. At that actual mark W and Z_h do not jump, so

    beta_post=beta_pre+Delta R_s^{t,Cplus},
    alpha_post=alpha_pre.

The product formula therefore splits TSO9 into a predictable even-Qq
operator and

    Delta R_s^{t,Cplus} Delta[O*phi_n](Z_s).         (TSO10)

Both terms use the SAME impending clock. The current clock is deleted only
in the definition of the comparison test M0 and in the separate bare
Palm-prior response; it is not deleted in this martingale increment.

The predictable incoming recent pair is n0+e_q. Split it into n0 and e_q.
RCC1 on the common baseline pair (m0,n0) gives a bound C_R q N0 for the
baseline recent-plus-old term. The selected upper-q mark law satisfies
E_Qq[|w|^2 Omega_R(w)^2]<=C_R q, uniformly for q in the fixed bounded
range; an untruncated Gaussian is one permitted case, and the bounded-
increment RSG selection also obeys this estimate. Independently of the
ratio size, rational observation gives

    |D_v^2 log(1+n0/m0)|<=C_R.

Symmetry and Taylor's formula thus bound the signed e_q contribution by
C_R q K_ell mass(rho0). Consequently the expected predictable scheduled
state term is absolutely summable against the B intensity, with bound

    C_R integral_0^(T-ell) [N0(s,s+ell)+K_ell] ds
                                     integral q nu_B(dq).   (TSO11)

The optional term TSO10 is paid by the same ONE Hilbert martingale as in
TSO3, now taking its scheduled B-mark jumps under the complete clock C.
Its total B jump energy is a subset of its full jump energy. Hence

    E sum_B |Delta R_s^{s+ell,C}|^2
                         <=a_max^2 T k_(ell,h).

Rational Lipschitz bounds apply to phi_n even though its M0 comparison
uses the deleted clock. It is measurable before the physical mark when
the full time/q clock is retained. Moreover

    E sum_B |w_s|^2 <= C T integral q nu_B(dq).

Cauchy--Schwarz on the actual scheduled-mark sum therefore bounds the
absolute integrated optional contribution by
C_R a_max T sqrt(k_(ell,h)). Mecke converts the same actual B sum to
the q-Palm integral in TSO9; it does not change this nonnegative bound.

Combining TSO11, the bounded recent masses, TSO8, and the last estimate
gives for ALL A, REST, and scheduled-B STATE contributions

    integral_0^(T-ell) |C_all_state(s,s+ell)| ds
       <=C_R T[1+exp(-ell/h)/h
                           +sqrt(min(ell/h^2,1/h))]. (TSO12)

The absolute values may again mean the total variation of the integrated
state measures, and the proof gives the corresponding dominating expected
absolute sums for the optional pieces. Constants include the fixed finite
B first-q moment. Finite annular clocks followed by the displayed square
and first-q bounds justify infinite bounded-q activity.

TSO12 does not include the response M0 -> tilde Mq, its bare incoming
Bregman term, or the common Gaussian current-q observation. Those are
the distinct PRV/RCI terms. In particular the B martingale energy here is
for conditional endpoint revelation with the impending clock fixed;
PRV's separate reclassification energy pays the change of clock prior.
Adding their bounds is legitimate; identifying the two entropy terms
would not be. The physical spatial current and terminal source terms
remain outside this state-operator estimate.

## TSO7. Exact terminal source/death balance and the critical coefficient

The remaining terminal weight contribution in TTH3 is also explicit for
the regularized perspective. All quantities below use the same retained
clock, current-state observation and terminal Doob pair. Let S be the
projection at current s of the actual accepted incoming birth rate at
terminal t, and let O be the corresponding old flag-growth projection.
No receiving-source measure is substituted for these conditional values.
Their actual bounded rates and alpha>=1 give

    0<=S<=a_max rho<=a_max m,
    0<=O<=C rho<=C m.

Put G=int m[r-log(1+r)]. Then 0<=G<=N and
int n log(1+r)=F_psi+G. Consequently the exact terminal derivative is

    T_weight=-(F_psi+G)/h
                 +(1/h)int S log(1+r)
                 -int O[r-log(1+r)].                (TSO13)

The inequalities log(1+r)<=r and r-log(1+r)<=r imply

    T_weight=-F_psi/h+E_weight,
    -N/h-CN<=E_weight<=a_max N/h.                   (TSO14)

After the bounded recent mass is averaged, E_weight is an absolutely
paid O(1/h) term for h<=1. This estimate does not use a receiving-source
gauge and gives no favorable multiple of F_psi beyond its exact death
coefficient one.

Combine this with the already constructed finite-parameter RCI12
balance, PRV6's fixed-moving-lag bare Palm estimate, TSO12, and the
RFS/GHC Gaussian-response comparison. Use RFS's scale-truncated B clock

    qmax=Q0 ell^(2/sigma)

at a fixed lag ell, with all other RSG/PRV assumptions retained. This
cutoff is fixed when differentiating in current or terminal time; it
is not silently differentiated as an additional variable. RFS then
gives its observation-response error uniformly O(1/h). A fixed q cutoff
instead requires exactly RFS's additional sigma range or its stated
threshold losses; no unrestricted fixed-cutoff claim is made here.

For the resulting actual fixed-lag family F_D(s)=F(s,s+ell), RCI12
therefore has the critical form

    P_phys^D(s)=dF_D(s)/ds+F_D(s)/h+E(s),
    integral_I |E(s)|ds<=C_I/h.                    (TSO15)

Here signed state and source errors are bounded in total variation, the
nonnegative Palm term is bounded in L1 by PRV6, and the RFS comparison
has its stated absolute integrated error. This invokes the RCI/TTH
balance at its proved positive-observation/regularization level and
its justified cutoff passages; it does not independently construct a
new retained-clock time derivative. Distributional time derivatives
and time-integrated signed measures are equally adequate.

In particular, for I=[a,b] contained in the permitted time range,

    integral_a^b P_phys^D(s)ds
       <=F_D(b)-F_D(a)+(1/h)integral_a^b F_D(s)ds+C_I/h, (TSO16)

and the reverse inequality holds with -C_I/h. The entropy endpoints
are retained; no initial trace or vanishing boundary value is assumed.
They can be paired with a smooth time cutoff using
integral chi dF_D=-integral chi' F_D instead.

TSO15--16 isolate the remaining strict-current problem. All displayed
chronological state, terminal-source and bare-Palm terms have their
actual laws and the stated payments. The coefficient of F_D/h is
exactly one. These identities do not replace it by a number below one,
compare F_D to the physical diagonal entropy uniformly as blur vanishes,
or close the target Holder estimate.

## TSO8. An alternative scheduled-B proof by exact reclassification

PRV gives a shorter proof of TSO6 on the same fresh-category assumptions.
Keep C as the clock with the current atom absent and let f_C be either
test DH(M0), pulled back through the no-current-atom observation. The
scheduled state term equals the expected POSTweighted state increment

    E sum_B beta_post^(Cplus)
                   [f_C(Z_post)-f_C(Z_pre)]         (TSO17)

for the recent component, and the analogous old expression. Indeed the
conditional expected postweight at the scheduled mark is its impending-
clock preweight. Subtracting the preweighted incoming test in TSO9
therefore gives exactly TSO17. This is a martingale conditional-expectation
identity, not a pointwise assertion that pre- and postweights coincide.

Apply PRV2 to TSO17. After current B is reclassified as REST, the original
posthistory and all A data are unchanged, and the clock argument is C in
both alternatives. PRV4's postvalue identification replaces
beta_post^(Cplus) by the actual beta_post^C on that REST posthistory.
The current B/q label is irrelevant to the future after the complete
original posthistory and remaining clock are specified. Hence TSO17 is
exactly

    E sum_REST integral J(dq|w) [j(w)/r_s(w)]
                   beta_post^C Delta f_C.           (TSO18)

Here r_s is the REST row, not a density ratio, and j is the selected B
physical density. The old component has the same identity. These are
the conditional-expectation versions on the joint Campbell sigma fields
of PRV, so no unsupported counterfactual-history evaluation is used.

Now split beta_post^C=beta_pre^C+Delta R_s^{t,C}. The predictable piece
uses exactly the no-extra-atom pair (m0,n0). Compensation with the
preserved REST row cancels r_s against J/r_s and leaves the deterministic
even selected row j. RCC1 and the finite moderated second moment of j
bound the recent-plus-old predictable term by C_R N0. In this proof
there is no predictable e_q correction.

The remaining term is the actual REST jump covariance, weighted by the
nonnegative reclassification factor j/r_s<=C0. Apply Cauchy--Schwarz on
that weighted jump measure. Its first square sum is bounded by C0 times
TSO5, and its second by

    C_R E sum_REST [j(w)/r_s(w)]|w|^2
                 =C_R T integral |w|^2 j(w)dw.

The last equality is ordinary predictable compensation; only this square
test, not the future-dependent postweight, is compensated directly.
This again gives C_R T sqrt(k_(ell,h)) at the fixed moving lag. Finite
annuli followed by the nonnegative square bounds justify the infinite
selected activity and signed integral by absolute integrability.

Thus the scheduled-B state payment may be based entirely on the same
deleted-clock REST source martingale used for the bare Palm estimate.
It proves the same TSO12 bound and leaves the incoming-prior Bregman
term and observation changes distinct. TSO6 remains a valid direct
impending-clock proof; TSO8 provides a second exact route with fewer
intermediate incoming-prior terms.
