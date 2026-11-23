# FSP36 — A true receiving packet pays the far-score copy current

21 November 2026 UTC. Author: `/root/direct_proof`.
**Auxiliary positive-original-row estimate; independent audit requested.**

This note retains an actual positive contribution of the full original
row. It improves the hard-cap copy clock to a sublinear log-risk clock
at sources whose actual relative square-root activity is not too large
at the observation age. The remaining bad-source risk and its actual
mass are explicit. No global bound for that risk is asserted.

The pointwise source condition is stronger than a finite total
Hellinger reserve. In particular, a posterior may concentrate on the
shrinking bad-source set. The final conditional comparison does not
prove that this obstruction is absent for the repository target.

## 1. Original receivers and normalized observation

Use the positive hard-cap kernel K_h in HCC36, with fixed structural
amplitude a_0 and cap c, normalized intensity `t_*=a_0 c^(-sigma)`
above the NQF/HLS threshold. Put

    r_h=c h^(1/sigma),
    Z=S_h^(-1)(y-z),
    s=|grad_V log p_(t_*)(Z)|,
    b_h(w)=a_0 1_(|w|<=r_h).                                (F1)

At one ACTUAL sending history, let the original even physical row
satisfy `lambda<=k(w)<=Lambda`, and let `Pi_w(dH')` be the actual
joint receiving-height conditional kernel of that physical mark.
The sending height H is finite. All receivers below are these
receivers, without an optimization or change of physical law.

Use DHC36's weight at a fixed epsilon>0:

    u=1+epsilon H,   Q=exp(u)>=e,
    g(H)=T(u)/T(1),
    T(u)=integral_u^infinity exp[-exp(r)]dr,
    b(H)=-g'(H)/g(H).
                                                               (F2)

DHC gives `b(H)H<=C Q log Q`, with a constant independent of
epsilon. Define the actual physical square-root activity rate

    A_g = integral k(w) integral
            [sqrt(g(H'))-sqrt(g(H))]^2 Pi_w(dH') nu(dw).
                                                               (F3)

Assume `A_g<infinity` at the source. The actual total reserve makes
this true at almost every source-time point in the original HSP
occupation measure. No pointwise uniform bound is inferred from it.

The original jump remainder, after the ORIGINAL height linear term
has been isolated, is

    J_h(y;z,H)=PV integral k(w) integral
       {g(H')K_h(y-z-(0,w))-g(H)K_h(y-z)
                    -g'(H)K_h(y-z)(H'-H)} Pi_w(dH')nu(dw).
                                                               (F4)

The cross is locally integrable by F3 and the kernel's bounded
second derivatives; the convex height remainder is nonnegative.
The expression is consequently meaningful with an extended positive
part. This convention does not subtract undefined infinities.
The causal copy subtracts exactly `g(H)B_h K_h(y-z)`.

Fix an exponent

    max(1,sigma)<rho<2,       eta=1-sigma/(2rho) in (0,1).
                                                               (F5)

There are structural constants gamma>0 and C<infinity, independent
of epsilon, with the following implication:

    h A_g/g(H)<=gamma
      implies
    J_h-g(H)B_hK_h >=-(C/h)g(H)K_h Q^eta.                 (F6)

This is the main positive-row statement. In contrast with a lower
estimate obtained using only `k<=Lambda`, it uses lambda through
a literal receiving packet outside the hard-cap copy support.

## 2. A complete upper bound for the copy in the vertical score

HLC32's globally bounded logarithmic Hessian gives, in normalized
coordinates,

    p(Z+e)/p(Z)<=exp[grad log p(Z).e+C_2|e|^2/2].

For vertical marks `e=(0,xi)` with `|xi|<=1`, even pairing yields

    p(Z+(0,xi))/p(Z)+p(Z-(0,xi))/p(Z)-2
       <= C(1+s^2)exp(s)|xi|^2.

Here the `|xi|^2` factor follows from the centered cosh expansion
and `exp(C_2|xi|^2/2)-1<=C|xi|^2`. Integration against the full
truncated stable measure is legitimate since sigma<2. Hence

    B_h K_h/K_h
       <=C r_h^(-sigma)(1+s^2)exp(s).                    (F7)

This is an upper bound on the complete copy generator. Its negative
part is harmless when the copy is subtracted.

## 3. A fixed original packet survives the actual height changes

Choose M>3 later. If s>0, let e be the unit direction opposite
`grad_V log p(Z)` and put

    E_+=B(Me,1),    E_-=-E_+,    P=E_+ union E_-.

Their nu masses are fixed positive structural numbers independent
of the direction. They lie outside the normalized copy cap.
The lower logarithmic Hessian bound gives, for xi in E_+,

    K_h(y-z-(0,r_h xi))/K_h(y-z)
       >=exp[(M-1)s-C_2(M+1)^2/2].                      (F8)

Write `c_*=(1-1/sqrt(2))^2`. A receiver with
`g(H')<g(H)/2` spends at least `c_* g(H)` in the square in F3.
After the substitution `w=r_h xi`, its k-weighted normalized
mark mass inside E_+ is at most

    r_h^sigma A_g/[c_* g(H)].                            (F9)

If this is at most `lambda nu(E_+)/2`, the good receivers retain
at least `lambda nu(E_+)/2` of k-weighted normalized mark mass.
Every such receiver has `g(H')>=g(H)/2`. Its actual incoming term
therefore contributes at least

    c_M r_h^(-sigma) g(H)K_h exp[(M-1)s],
    c_M=(lambda nu(E_+)/4)exp[-C_2(M+1)^2/2]>0.          (F10)

All other incoming terms on P are nonnegative. Since `H'>=0`,
the negative sending and height-linear terms on P are bounded by

    C_M' r_h^(-sigma)g(H)K_h[1+b(H)H]
       <=C_M'' r_h^(-sigma)g(H)K_h Q log Q.              (F11)

Both signs of the packet are retained. This is important for the
complementary original row to remain increment even.

## 4. The complementary actual row and proof of F6

On the complement of `r_h P`, the original row remains even and
lies between zero and Lambda. DHC36's full negative bound uses
only those two facts. HHD36 supplies the global lower logarithmic
remainder of order rho for the kernel itself. Applying the true
receiver inequality, rather than choosing new heights, gives

    J_(complement)/(gK)
       >=-C r_h^(-sigma)
          [s^sigma Q^(1-sigma)log Q
                     +Q^(1-sigma/rho)log Q].             (F12)

The source-specific holes in this row are allowed: for each fixed
output and source, `P=E_+ union E_-` is symmetric, and the DHC
estimate is uniform over all measurable even rows below Lambda.
No physical law is changed when this integral is split.

Choose a small fixed delta>0, for example `delta=eta/4`, and
then choose M so large that `M-1>2/delta+2`.
There is a structural S_0 such that whenever

    s>=S_0+delta log Q,                                    (F13)

the positive term F10 dominates F7, F11, and the negative terms
in F12. To check this explicitly, F13 gives `Q<=exp(s/delta)`;
each Q-polynomial and s-polynomial in those terms is bounded by
a structural multiple of `exp(2s/delta)`, while the copy term is
bounded by a multiple of `exp(2s)`. Increasing S_0 pays all fixed
coefficients, including the possibly small but positive c_M.
Thus the complete expression in F6 is nonnegative in this region.

On the complementary region `s<=S_0+delta log Q`, apply DHC's
full-row negative bound directly, retaining all actual receivers.
It and F7 give a lower bound by minus

    C r_h^(-sigma)gK
       [Q^delta(1+log Q)^2
         +Q^((1-sigma)_+)(1+log Q)^(sigma+1)
         +Q^(1-sigma/rho)log Q].                         (F14)

Every displayed power is strictly below eta; logarithms can be
absorbed with a structural constant. Thus F14 is bounded by
`C r_h^(-sigma)gK Q^eta`.

Finally choose gamma in F6 small enough that
`c^sigma gamma <= c_* lambda nu(E_+)/2`.
Then F9 is paid at every good source. Since
`r_h^(-sigma)=c^(-sigma)/h`, the two score regions prove F6.
All constants are independent of epsilon. The original lower row
is used only in F10, and is not counted a second time.

## 5. Exact bad-source ledger on an actual weighted population

At a physical time let the actual original source base have mass m,
and let `A_g(omega)` be its predictable conditional physical activity
rate. The common observation is independent of that actual history.
Define the good and bad source events

    G_h={h A_g/g<=gamma},       B_h^src=G_h^c,
    M_bad=sum_i E[1_(I=i)1_(B_h^src) g],
    A_tot=sum_i E[1_(I=i) A_g].                           (F15)

For almost every physical time with finite A_tot,

    M_bad <=(h/gamma) A_tot.                             (F16)

Let beta_i be the frozen Brier Euler losses of the SAME total
weighted observed populations, and write

    D_bad=sum_i E[1_(I=i)1_(B_h^src)g
                       integral K_h(y-Z)beta_i(y)dy],
    D=D_good+D_bad,       L=1+log(m/D).                    (F17)

These are partial Euler integrals; they are not the Brier risks
of separately refitted populations. In particular the decision
rule has not been changed on either source event.

F6 and the DHC height-moment calculation bound the good-source
current by `-(C/h)D L^eta`. DHC's complete negative physical
estimate, applied on the bad sources with their unchanged beta,
has the same upper magnitude after enlarging C. The function
`x[1+log(m/x)]^eta` is increasing for `0<x<=m`, so a partial
risk D_bad can be bounded by the full risk D in this step.

For the bad-source COPY term, use HCC's exponential-moment proof
on the base weighted by `1_(B_h^src)g`, of mass M_bad. Its decision
weight is just beta_i in [0,1], still with total D_bad. This proves
the complete lower bound

    sum_i E integral beta_i [J_h-g B_h K_h]
       >=-(C/h)D L^eta
          -(C/h)D_bad[1+log(M_bad/D_bad)].                 (F18)

At zero bad mass the last term is zero. The actual height source
remains separately bounded by `C epsilon A D L` with its negative
sign, as in DHC36. The other actual singular/continuous convexity
terms retain their favorable signs. Actual exits or births retain
their separate same-law secants.

F16 alone does NOT bound `D_bad/D` away from one. Thus F18 is not
a sublinear complete clock for arbitrary native populations. An
arbitrarily small source population can still carry most of a very
small posterior risk. The remaining term is an explicit source-aware
version of that obstruction, rather than a universal copy coefficient
with the lower physical row discarded.

## 6. A conditional closure interface, with its extra premise explicit

Suppose, in addition to a complete same-law native balance and a
global quantitative low-height gap, that on the whole relevant
source carrier

    A_g/g <=R<infinity                                      (F19)

uniformly in physical time, with one fixed R. Then there are no bad
sources for `h<=gamma/R`, and F18 together with DHC's actual source
gives along a true decreasing-age characteristic

    dL <=[(C/h)L^eta+C epsilon A L]dt.                    (F20)

The substitution `U=L^(1-eta)` and a physical-time integrating
factor give

    L(h)<=C_epsilon[1+log(1/h)]^(1/(1-eta)).               (F21)

The DHC native fine face, with its ACTUAL hard-cap noise term kept,
has `L(h)>=c h^(-nu)` for some positive nu at every fixed epsilon
and a sufficiently small fixed height threshold slope. It would
contradict F21. The coarse risk is positive for two nonzero finite-
height colors, although its lower bound can depend on epsilon.

This conditional comparison is materially stronger than the crude
linear-logarithmic copy clock: its fine exponent is not required
to exceed `1+1/sigma`. Its missing premise is F19, or a substitute
that pays the bad-source risk in F18. Finite total original activity
and the pointwise annular consistency of ARC36 do not imply F19.
Classical-stage bounds that diverge with the approximation index
also do not supply it in the required native limiting order.

## Exact provenance

- HCC36, `direct_hardcap_copy_clock_and_native_noise_ceiling.md`,
  `4e832df0e8d5ec180915bb537d52f5bf02af307f`, supplies the complete
  copy entropy bound, its own-noise moment, and the fine noise cap.
- HLC32, `research/2026-11-19-morning-continuation/notes/alternative_hardcap_logarithmic_hessian_and_translation_entropy.md`,
  `1ebd563ca1b228bb7b1c50e4796836dd92aada3a`, and its matching
  audit `e1c8b3cf07f772f02ad68426c8ff3353fef76d80`, read completely.
- HHD36, `particle_hardcap_hessian_decay_and_holder_score.md`,
  `6c2c71442085f65e08840812a61c60ee935cc464`, independently audited
  at `3f0015fa819dc5cfb58f058dd3e896d74970be8d`.
- DHC36, `particle_double_exponential_height_conjugate_and_noise_cap.md`,
  exact blob `a2bf61c777c231a1b5c5f92b8d54f568c185e086`, read
  completely before this derivation.
  The precise inputs are the all-receiver formula D8, the lower
  bound D11 for every EVEN row between zero and Lambda, and the
  original-source/output moment arguments D19--D23.
- ARC36, `particle_actual_receiver_annular_height_consistency.md`,
  `68bd1d02038f387a3ab02e8ad6e334d7c266a85e`, records the earlier
  annular consistency estimate jointly discussed in this lane.
  The new step here is the far-score original packet F10 and its
  use to remove the linear copy clock on the good sources.

