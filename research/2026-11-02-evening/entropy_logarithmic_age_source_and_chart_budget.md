# Logarithmic source-age budgets and the actual receiving Bregman payment

Date: 2026-11-03. Author: /root/entropy_gate, with independently co-derived
size-biased moment and reverse-Doob estimates from /root.
Status: auxiliary quantitative refinement; independent audit requested.
The additive-constant entropy gate remains open.

## LAC1. Scope, one age, and all retained faces

Keep exactly the EOS-selected scalar BOUNDED-JUMP whole-graph law used
by RTP/RBE/FPE/FAT. Its genuine annular source has constant rate lambda_0
and count N. All expectations, source coins, incoming means and receiving
traces below belong to this same law. This note makes no full-tail
extension of that inherited scope.

Fix a deterministic horizon T>0, chosen among the admissible entropy
endpoints, start the standard age with zero initial age, and write

    c=1/h>=1,
    T_h(t)=c integral_(0,t] exp[-c(t-s)]dN_s,
    a_h(t,z)=E[T_h(t)|Z_t=z],
    psi(a)=(1+a)log(1+a)-a,       B_h=1+psi(a_h),
    L_c=log(1+lambda_0+c).

The physical-right regulated version is A_h. FAT's ONE receiving trace
gamma_h satisfies A_h(t)=gamma_h(t,Z_t) at every physical jump and
A_h(t-)=a_h(t,Z_(t-)) there. At a source, abbreviate these values by a and
g. In particular g is NOT being identified with a+c or with a source-Palm
conditional label mean. All interval identities retain both entropy
faces. Deterministic interval endpoints below are admissible, or the
corresponding canonical one-sided faces are understood.

Use I=(u,v) subset (0,T), ell=v-u, and H(t)=E psi(a_h(t,Z_t)). Estimates
also apply on the whole age horizon with its initial zero face.

## LAC2. Exact first and second moments give a logarithmic entropy bound

The original compensated source equation, or its actual Poisson law,
gives, with m_t=lambda_0(1-exp[-ct]),

    E T_h(t)=m_t,
    E T_h(t)^2=m_t^2+(lambda_0 c/2)(1-exp[-2ct])
               =m_t^2+(c/2)(1+exp[-ct])m_t
               <=m_t(lambda_0+c).                         (LAC1)

Conditional Jensen gives E a_h=m_t and E a_h^2<=m_t(lambda_0+c).
If m_t>0, apply Jensen to log(1+a) under the probability with density
a/m_t. If m_t=0, a=0 almost surely and the conclusion is immediate.
Thus

    E[a_h log(1+a_h)]
       <=m_t log(1+E a_h^2/m_t)
       <=m_t L_c<=lambda_0 L_c.                            (LAC2)

Since 0<=psi(a)<=a log(1+a),

    0<=H(t)<=lambda_0 L_c,
    E B_h(t)<=1+lambda_0 L_c,
    integral_I E B_h(t)dt<=ell(1+lambda_0 L_c).             (LAC3)

These bounds hold at the admissible entropy endpoints as well. They use
ordinary posterior moments, not values assigned to exceptional phases.

## LAC3. The unshifted source gain and total phase source

Write the four nonnegative FPE6 masses on I as

    G_I=E sum_(source in I) [psi(a+c)-psi(a)],
    D_I=c integral_I E[a_h log(1+a_h)]dt,
    J_I=E sum_(source in I) D_psi(a+c || g),
    R_I=E R_psi,non(I).

Here D_psi(x||y)=psi(x)-psi(y)-psi'(y)(x-y). Source compensation is
legal for a=A_h(t-), which is forward predictable. Since

    psi(a+c)-psi(a)=integral_0^c log(1+a+r)dr
                     <=c log(1+a+c),

ordinary Jensen and the constant ORIGINAL source rate yield

    G_I<=lambda_0 c ell L_c,
    D_I<=lambda_0 c ell L_c.                              (LAC4)

An alternative source bound is
G_I<=lambda_0 ell[c log(1+c)+lambda_0], obtained from
c log(1+a+c)<=c log(1+c)+a.

The scalar FPE balance is exactly

    H(v)-H(u)=-D_I+G_I-J_I-R_I.                           (LAC5)

Consequently

    J_I+R_I<=G_I+H(u)<=lambda_0(c ell+1)L_c.               (LAC6)

As a PHASE measure with its actual post-source convention,
Q_h=G_measure-D_measure-J_measure-R_measure. Its negative summands
have total mass G_I-[H(v)-H(u)] by LAC5. Hence the useful total-variation
bound is

    |Q_h|(I x phase)
       <=2G_I-[H(v)-H(u)]
       <=lambda_0(2c ell+1)L_c.                           (LAC7)

This is an upper bound; positive and negative summands may cancel after
phase projection. No lower bound for the total variation is inferred.

There is, however, a genuine lower bound for the specified positive
summand: psi(a+c)-psi(a)>=psi(c) for a>=0. Therefore

    G_I>=lambda_0 ell psi(c)
       =lambda_0 ell[(1+c)log(1+c)-c].                    (LAC8)

Thus this particular unshifted positive source term has leading size
c log c even though its NET contribution need not. Dropping all negative
pieces cannot improve it to O(c). Quadratic entropy would instead have
a real source contribution lambda_0 ell c^2/2; that is the scale used by
the coarse quadratic domination in OCC23, not a necessary scale for psi.

## LAC4. A single global reverse martingale controls the receiving age

RTP1 gives the decreasing marked-future filtration G_t^T and

    a_h(t,Z_t)=E[T_h(t)|G_t^T]

at almost every ordinary deterministic time. The pathwise inequality
T_h(t)<=c N_T consequently implies

    a_h(t,Z_t)<=c E[N_T|G_t^T].                            (LAC9)

Choose a deterministic countable dense subset of good times. In decreasing
physical time the conditional expectations on the right form a genuine
nonnegative reverse martingale; the ordinary L2 Doob inequality, first
on finite ordered subsets, gives

    E sup_goodtimes E[N_T|G_t^T]^2<=4 E N_T^2.

The common regulated version A_h is recovered from those good times.
Right continuity and the retained endpoint convention therefore imply

    E sup_(0<=t<=T) A_h(t)^2<=4c^2 M_2,
    M_2=E N_T^2=lambda_0 T+(lambda_0 T)^2.                 (LAC10)

This avoids exponentials in T/h and does not require a source event to
be a stopping time for the reverse filtration. In particular, using the
ACTUAL source trace and then pathwise Cauchy--Schwarz,

    E sum_(source in (0,T)) g
       <=E[N_T sup_t A_h(t)]<=2c M_2.                     (LAC11)

For a smaller interval I one may replace the first N_T in that estimate
by N(I), giving 2c sqrt(E N(I)^2 M_2). There is no hidden receiving-Palm
Jensen assertion: LAC11 follows from an actual path supremum.

For example, Jensen on the finite source measure itself now gives

    integral_(source (0,T)) log(1+g) d beta_source
       <=lambda_0 T log[1+2c(1+lambda_0 T)].               (LAC12)

When lambda_0=0 there are no sources and all these source assertions
have the evident zero interpretation.

## LAC5. The ORIGINAL source Bregman term costs only O(c)

For a,g>=0 the exact unshifted Bregman expression is

    D_psi(a||g)=psi(a)+g-(1+a)log(1+g)<=psi(a)+g.          (LAC13)

Compensate psi(a) at the predictable incoming state, but use LAC11 for
the receiving state. On the whole horizon, or with the evident smaller
incoming integral on I,

    J_I^old:=E sum_(source in I) D_psi(a||g)
       <=lambda_0 integral_I H(t)dt+2c M_2
       <=lambda_0^2 ell L_c+2c M_2.                      (LAC14)

Consequently, for c>=1,

    h J_I^old<=2M_2+lambda_0^2 ell log(2+lambda_0).        (LAC15)

The elementary fact used here is that log(1+lambda_0+c)/c decreases
for c>=1. This O(1) normalized payment concerns D_psi(a||g), the actual
reverse jump at a source. It does NOT concern the shifted projection
defect J_I=E sum D_psi(a+c||g) in LAC5, which is a different nonnegative
quantity and can carry the critical logarithm.

The source incoming logarithm is also uniformly paid:

    integral_(source in I) log(1+a) d beta_source
       =lambda_0 integral_I E log(1+a_h)dt
       <=lambda_0 ell log(1+lambda_0).                   (LAC16)

## LAC6. Exact receiving-positive source and the still-open constant

RBE6/FPE3 is the scalar identity

    psi(a+c)-psi(a)-D_psi(a+c||g)
                    =c log(1+g)-D_psi(a||g).             (LAC17)

Accordingly Q_h has the exact signed phase decomposition P_h-N_h with

    P_h=c log(1+gamma_h) beta_source,post,
    N_h=c a_h log(1+a_h) mu dt
           +D_psi(a_h||gamma_h) beta_source,post+R_h^psi. (LAC18)

Both P_h and N_h are positive finite measures. This does not select a
normal positive subcurrent: it specifies the actual signed phase source
of the already constructed current. In particular the ordinary decay
and the complete non-source reverse remainder remain present.

For the actual signed BASE current C_h^psi in RBE10/FAT4, let
L_src,I=integral_source log(1+g) and L_in,I=integral_source log(1+a).
Then, including the entropy faces already built into C_h^psi,

    h C_h^psi(I)=L_src,I-h R_I-L_in,I-h J_I^old.           (LAC19)

LAC15--16 give a structural finite C_T such that

    L_src,I-h R_I-C_T <= h C_h^psi(I)
                         <= L_src,I-h R_I.               (LAC20)

Thus the desired additive-constant receiving estimate
h R_I>=L_src,I-C is equivalent, up to paid constants, to the desired
uniform upper bound h C_h^psi(I)<=C. The source-jump Bregman itself
does not contain an unaccounted logarithmic loss. No uniform bound for
the remaining difference L_src,I-h R_I is proved here.

Equivalently, LAC5 or the original source form gives

    h R_I=L_src,I-integral_I E[a_h log(1+a_h)]dt
                    -h[H(v)-H(u)]-h J_I^old.             (LAC21)

The middle ordinary-age entropy is currently only O(log c). Retaining
this exact term is essential; its leading-order cancellation cannot
be replaced by the required additive constant.

## LAC7. Consequence for the owned chart, with fixed cutoffs

Use the same compact phase cutoffs, exterior cemetery speed M, and
source-stretch measure beta as FSC/TCM/OCC. Keep all these cutoffs fixed
as h decreases. Their exact source estimates OCC19--22 imply

    beta((0,T))+M_0
       <=C_cutoffs[1+|E_h|+|Q_h|],
    E_h=B_h dt mu.

By LAC3 and LAC7,

    |E_h|<=T(1+lambda_0 L_c),
    beta((0,T))+M_0<=C_(cutoffs,T,lambda_0)
                              c log(e+c).               (LAC22)

The same bound controls the moment sources q,b and the added cemetery
mass in their stated construction. It is an improvement of OCC23,
not a uniform chart bound. Multiplication by h leaves O(log(1/h));
neither an additive entropy constant nor the positive source-cohort
normal restriction follows.

All actual entropy receiving traces remain FAT's gamma_h. Reweighting
the original source by a positive function of this trace does not turn
B_h mu into a conservative new process and does not identify a new-law
Palm kernel. The owned-chart and original-chart transition remains a
separate issue, as in WCO.

## Sources and provenance

- RTP, `research/2026-11-02-window/root_reverse_tag_projection_time_regularity.md`:
  exact original count moments and the marked-future identity RTP1.
- RBE, `research/2026-11-02-window/current_reverse_entropy_source_bregman.md`:
  actual two source traces, entropy faces, RBE5--7 and RBE10.
- FPE, `research/2026-11-02-window/current_full_phase_reverse_entropy_balance.md`,
  frozen 2e4c173f72fdad9b71a21afb867c032fc7fa156b:
  exact physical-right full phase source and original generator.
- FAT, `entropy_full_row_age_trace_and_coin_assembly.md`,
  frozen e1c476a9eeac57fc19e5a1d3fb5bf6602db074e2:
  one actual receiving field at every physical jump, with source coins.
- OCC, `entropy_owned_chart_compact_entropy_calculus.md`,
  frozen 5697a2620905ca513212dd908f0ba104edf18ed5:
  completed owned chart, source stretch and exact active entropy work.

The logarithmic source upper scale and the unresolved additive constant
are already present in RBE/FAT. A targeted full reread also recovers
`research/2026-11-02-window/current_source_jump_remainder_scale.md`
(JRS), frozen 669d0ae0eef7a3a29a5dceaee6cb05fdf376073b. JRS2 proves the
STRONGER assertion h D_psi(a_h||g_h)->m_0 in source L1, where m_0 is
the coherent entrance-age atom. JRS4 already gives the asymptotic exact
scaled current isolation, and JRS3 cites ASP18--19 for the logarithmic
ordinary moment. Those conclusions are not new here.

The present contribution is a short direct global reverse-Doob payment
with explicit constants, together with its application to the NEW
owned-chart completion: OCC23 improves from O(h^-2) to
O(h^-1 log(e/h)). LAC19--21 reproduce the inherited signed gate in this
quantitative notation. No first discovery of ordinary logarithmic
entropy, the O(h^-1) source Bregman scale, or the source-current isolation
is claimed. JRS's finer entrance-atom limit is not needed in LAC's proof.
