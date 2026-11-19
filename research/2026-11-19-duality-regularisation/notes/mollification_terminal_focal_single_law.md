# A terminal focal law for one concavely transformed forecast envelope

Date: 2026-11-19. Author: `/root/kinetic_mollification`.
Status: auxiliary construction candidate, precision revision 2;
independent audit requested. The prior frozen version
`0224cc3c5bae660860b5608200f4567bfc05aa78` is preserved exactly in
`../versions/mollification_terminal_focal_single_law_0224cc3.md`.
This note writes the terminal source-realisation left conditional in
`mollification_concave_metric_payment.md`, frozen blob
`d85d2f59f7b635d8ed00986321c704eb4a6d58da`. The conclusion concerns
ONE selected envelope and one actual law. No common immutable-color
law, Markov uniqueness, terminal curvature trace or uniform receiving
velocity bound is claimed.

The construction uses only fixed-stage bounded classical inputs,
SCM32's uniform extremal Jensen approximation, ordinary tightness of
even stable characteristics, and the explicitly stated contact
compactness below. The native instantiation retains the original
classical index and every original receiver.

## 1. Precise input assumptions

Fix T>0, sigma in (0,2), and lambda,Lambda. Let g be a bounded
nonnegative original receiving field, C1 in (t,x) and C2 in v,
locally with continuous bounded derivatives. A finite union of such
fields is allowed, retaining the selected field index as part of a
contact. Write 0<=g<=L0 and choose levels 0<H<L0.

On every original sender that occurs among the low contacts specified
below, suppose

    (partial_t+v.grad_x)g+L_k g<=S,
    lambda<=k(t,x,v,w)=k(t,x,v,-w)<=Lambda,            (T1)

with a deterministic S>0. No original equation is required at a far
receiver merely because it appears in the full integral.

Set c(t)=T-t and prescribe, independently of any smoothing parameter,

    Q(t)=Q0 c(t)^(-2-2/sigma)[log(eT/c(t))]^p,
    p>(2-sigma)/sigma,        0<=t<T.                (T2)

The harmless change log(e/c) to log(eT/c) permits any fixed T; its
derivative and integrability calculation are identical. Define

    U(t,Y)=inf_(a,v)[g(t,a-c(t)v,v)+Q(t)|Y-a|^2].     (T3)

Assume the following CONTACT conditions, not just an a.e. assertion:

1. For bounded Y, t in [0,T], c in [0,T], and every level L<L0,
   competitors with g(t,a-cv,v)<=L and bounded a have bounded v,
   uniformly in those parameters. The corresponding closed sets are
   compact. This is automatic for the capped classical native inputs
   after applying the audited fixed-alpha contact-compactness result
   before choosing their original source index.
2. In a fixed bounded forecast source region, every true contact of
   (T3) with U<H, and its declared local contact buffer, is an original
   source-valid sender for (T1), uniformly for all t<T. The quadratic
   penalty bounds a by sqrt(H/Q(0)), so the uniformity in Q is genuine.
3. The cap may be chosen constant above a finite original height.
   More generally, its limit L0 along departing competitors is uniform
   on bounded forecast parameter sets. This supplies the harmless high
   plateau alternative when the infimum equals L0.

The low-contact conditions are fulfilled for the native B=0 fields at
each FIXED sufficiently small alpha; their compact radius may depend on
alpha. They are not a uniform-alpha receiving theorem.

## 2. The continuous terminal field

Define

    U(T,Y)=inf_v g(T,Y,v).                            (T4)

Then U extends continuously to [0,T] times each bounded Y set, and

    U(t,.) -> U(T,.) locally uniformly as t increases to T. (T5)

To prove this, consider any t_n->T and Y_n->Y. A fixed finite v and
a=Y_n give the upper limit at most g(T,Y,v); then take the infimum.
If a subsequence of near-minimizers has value below L0 by a fixed
amount, the contact condition bounds a_n and v_n uniformly. The
penalty implies a_n-Y_n->0, while c(t_n)v_n->0. Passing to a subsequence
gives the lower limit at least inf_v g(T,Y,v). If no such strict
sublevel occurs, the limit is L0 and the same lower conclusion holds.
The identical compactness argument proves continuity of (T4) and
uniform convergence on compact Y sets by contradiction. At each
preterminal compact interval, U is locally time Lipschitz on every
buffered strict low sublevel, and is globally semiconcave in Y with
coefficient Q(t). No time-Lipschitz claim at a high plateau is needed.

For fixed beta in (0,1), set

    F(t,Y)=[U(t,Y)+S(T-t)]^beta,       0<=t<=T.       (T6)

F is bounded and continuous through T. On every interval ending
strictly before T it is locally time Lipschitz on the buffered strict
low sublevel and semiconcave with a finite coefficient, since S(T-t)
is then bounded below. There is no epsilon-to-zero singularity on
such a fixed truncated interval.

## 3. The transformed source and row-independent positive costs

Let ell=lambda/2, m=(Lambda+lambda)/2 and r=Lambda/2. Define the
widened extremal P^- using the interval [ell,Lambda+lambda/2]. The
audited original contact comparison gives a.e. on the buffered low strip

    partial_t U+P^-U+R <= S+(Q'/Q)P,
    P=|grad_Y U|^2/(4Q),                             (T7)

where R contains the original positive curvature and receiving-gap
costs. For the construction it is enough to retain R=0. For an
additional retained R, assume its finite-annulus contact integrands
are nonnegative and continuous, or lower semicontinuous, in the
declared sender/contact/mark variables on the source buffer. The
row-independent absolute curvatures and receiving gaps from the
audited source comparison have this property. Arbitrary Borel costs
weighted by an original measurable row are not included merely because
g is continuous. The additional cost passage is specified below.

Put u=U+S(T-t), gamma=sigma/(2-sigma), and define the BASE concavity
integral without a row by

    G_beta(t,Y)=int [u^beta+beta u^(beta-1)
                     (U(t,Y+cw)-U(t,Y))
                        -(U(t,Y+cw)+S(T-t))^beta]nu(dw). (T8)

It is nonnegative. The gradient-ball estimate and Young inequality in
the frozen analytic note can retain the row-independent remainder
ell G_beta/2: use Gamma_q>=ell G_beta when absorbing the metric charge.
Consequently

    partial_t F+P^-F+beta u^(beta-1)R+(ell/2)G_beta
        <=d_Q(t)u^(beta+gamma),                     (T9)

where d_Q is integrable up to T and obeys the exact bound in that note.
Choosing the minimizing row for F only decreases its generator, so
the displayed costs remain valid in (T9). The locally L1 interpretation
of (T9) follows from semiconcavity/BV, bounded full tails and the
nonnegativity of its costs, as in SCM32.

On a live strip U<H let M=H+ST and

    A(t)=M^gamma int_0^t d_Q(s)ds.                    (T10)

A is finite and continuous through T. The right side of (T9) is at
most A'(t)F on that strip.

## 4. A continuous full row and actual approximating laws

Fix a positive selector parameter e>0 and sigma<kappa<2. Set
psi(w)=min(|w|^kappa,1). The proposed limiting row is

    q_e(t,Y,w)=m-r delta_(cw)^2 F(t,Y)
                /sqrt[(delta_(cw)^2F(t,Y))^2+e^2 psi(w)^2]. (T11)

For every w!=0 this is continuous in (t,Y), even in w, and has the
fixed bounds ell<=q_e<=Lambda+lambda/2. At T, c=0 and its continuous
extension is q_e(T,Y,w)=m. Continuity there follows from (T5), not
from a bounded Q(T).

Choose delta_n down to zero. Let F_n=F*rho_(eta_n) be a fixed spatial
convolution in Y, with eta_n down to zero chosen AFTER delta_n so that
on [0,T-delta_n] and the prescribed source buffer:

- every sampled U lies below H whenever the unsmoothed sender height
  lies below one fixed smaller level;
- the complete positive extremal Jensen error is at most 1/n;
- F_n-F tends uniformly to zero, including at the initial anchors.

These choices are possible at each truncated interval by SCM32's
bounded-Lipschitz semiconcave estimate. There is no time-dependent
mollifier and hence no omitted derivative of its width. Define q_(e,n)
by (T11) with F_n. The exact sign error is bounded by

    E_e=(r e/2)int psi(w)nu(dw)<infinity.             (T12)

For each n, an ACTUAL conservative kinetic law for q_(e,n) exists by
the following direct approximation. First retain |w|>rho. Interlace
the resulting finite-rate jump kernel by Poisson thinning. Between
jumps V is constant, Y is constant and X=Y-c(t)V follows X'=V.
The full interval bound and evenness give uniform conditional stable
maximal bounds, tightness of V, and tightness of its integral X.
For every smooth compact test, the deleted paired core has size at
most C rho^(2-sigma), uniformly in the source. On each fixed annulus
the coefficient is continuous in (t,Y), so the truncated martingale
identities pass under weak path convergence. Then remove the core
and outer cutoffs by their uniform paired/tail bounds. The result has
exactly the full original-sized jump mark w, row q_(e,n), zero symmetric
truncation drift, no continuous velocity martingale, and X'=V.

This proves existence for this chosen continuous row; it makes no
claim of weak or strong uniqueness. The actual source is evaluated
on these new laws only after their construction. At almost every time
the smoothed source holds at every buffered sender, as SCM32 proves,
so stopped Dynkin applies with all literal receiving values retained.

## 5. Honest stopping and a terminal limit

Choose an inner bounded forecast region and a height threshold strictly
inside the source buffer, for example a level h in (H/4,H/3). Use the
honest first exit of (t,Y_t) from that inner region or from U<h. The
comparison uses the ORIGINAL unsmoothed U to define this stop; F_n is
only the smooth source test. Its endpoint may overshoot and is not
clipped. The construction before exit is an actual full law, and it
can be continued after exit with any admissible constant row without
altering the stopped ledger.

For each n, through T-delta_n the source bound gives

    E[e^(-A(theta_n))F_n(theta_n,Y_(theta_n))]
       +E int_0^(theta_n) e^(-A(s))
          overline[beta u^(beta-1)R+(ell/2)G_beta] ds
       <=E F_n(0,Y0)+(E_e+1/n)T,                    (T13)

where theta_n is the true exit or T-delta_n, whichever comes first.
The bars denote the same spatial convolution, with its original
sampled contacts. The factor A and every source offset are evaluated
at the true stopped time.

Uniform stable characteristic bounds give full-path tightness on
[0,T], independently of Q and n. Because F_n converges locally
uniformly to F and e is FIXED positive, q_(e,n) converges uniformly
on compact source/time sets and fixed mark annuli to q_e. The same
paired-core and tail estimates as above identify every subsequential
limit as an actual law with row q_e and its canonical kinetic lift.
This limit includes a finite cadlag V_T and the exact identity

                              X_T=Y_T.               (T14)

The source stopping can be made continuous under this path passage
by choosing inner region radii and h from their almost-everywhere
continuity levels. More precisely, apply the generalized inverse to
the running supremum of each continuous scalar observation of the
cadlag path. This inverse is monotone in the threshold and has only
countably many discontinuity levels. Also exclude the at most countably
many exact jump endpoint levels. At all remaining thresholds, J1 path
convergence gives convergence of the exit time and of the literal
post-exit evaluation: a strict jump crossing retains its overshoot,
and a continuous crossing has a continuous endpoint. Fubini permits
deterministic good levels in any prescribed open buffer interval,
or equivalently independent continuous threshold levels chosen at
birth. Use a countable set of rational terminal times before the
cadlag/continuous-test extension. Neither choice conditions on future
survival. The limit stop is an honest exit of the LIMIT original path.

With those buffered levels, theta_n tends to theta=tau wedge T.
Boundedness and continuity of F, including (T5), pass the literal
endpoint in (T13). The integrable A' permits the same passage of
the deterministic discount. The nonnegative costs pass by Fatou,
first on preterminal compact intervals and fixed mark annuli, then
by monotone increase. For G_beta this is immediate from (T8), whose
finite-mark integrand is continuous there.

For an original-contact cost in R of the continuous/lower-semicontinuous
annular class specified after (T7), retain the sampled contacts in the
approximating occupation/control measure. On the source buffer their
action set is compact by assumption, and their graph is closed. Weak
limits therefore remain TRUE contacts. On a fixed mark annulus the
original g values and receiving gaps are continuous functions of
sender, contact and mark. Bounded continuous past tests give the same
limit in the actual joint history. Increasing annuli passes the full
nonnegative original curvature and gap reserves. This is a relaxed
contact control on the actual law, not evaluation of g at an unrelated
center state. One may omit R if no such contact-cost data are supplied.

Thus at least one actual terminal law with row (T11) satisfies

    E[e^(-A(theta))F(theta,Y_theta)]
       +E int_0^theta e^(-A(s))
            [beta u^(beta-1)R+(ell/2)G_beta] ds
       <=E F(0,Y0)+E_e T.                           (T15)

The same argument with bounded continuous past tests yields the
corresponding stopped source supermartingale; (T15) is its expectation
form. No density of the limiting law or absolute continuity of its
occupation is used.

## 6. Native instantiation and exact scope

For a capped native g_(i,j), fix the physical horizon T, the schedule
(T2), height/source buffers, beta and e. Then fix a sufficiently small
alpha. The audited B=0 compactness theorem gives the contact compact
uniformly in c in [0,T] and Q>=Q(0). Choose the ORIGINAL classical
index j large enough to place it and its buffer inside the original
equation region. The complete cap of every original receiver is retained.
Take S to be a fixed deterministic majorant of A_j on those indices.

Apply the construction at this fixed original stage. Its constants in
the source bound depend on S,H,T,Q0,p,beta and the stable tuple, not
on the contact radius or on the terminal truncation. The subsequent
original classical limit is still at FIXED alpha and fixed T, before
any outer alpha limit. Complete original receiver costs pass first on
annuli with their contact controls and then by positivity. The terminal
observable on a surviving low strip is exactly

                   U_i(T,Y_T)=inf_v g_i(T,X_T,v),      (T16)

because X_T=Y_T and c(T)=0. No original spatial displacement remains.

At an exact own zero birth, the right side of (T15) is bounded by

                              (ST)^beta+E_e T.       (T17)

The sign parameter may be made arbitrarily small. A separate limiting
selection could remove it, but its positive value already gives the
continuous row and the stated actual theorem.

This is a selected one-envelope terminal source law. Different input
envelopes generally produce different rows. Nothing in (T15) supplies
a common strong Markov family, an immutable-color retention theorem,
a fixed-time original-curvature trace, or a receiving velocity bound
uniform in alpha. A terminal spatial overlap comparison must verify
its own law/row hypotheses and must not turn an ordinary-time reserve
into a free cost at the single focal time.
