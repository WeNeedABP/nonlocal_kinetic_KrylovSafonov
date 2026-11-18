# LVO30 — Localized oscillatory moments under the actual full row

Date: 2026-11-18. Author: `/root/communication`.
**Proved actual-time lemma and a stronger original-mark phase refresh.**

The requested application is a genuinely evolved microscopic cosine
under an arbitrary actual row, not a stationary-prior substitution.
Section 2 proves the localized Dynkin estimate directly. Sections 3--4
give a stronger scalar two-sign statement using a flagged channel of
the ORIGINAL marks. Both retain every future mark and every large tail.

## 1. Law, cutoff, and short physical horizon

Let V be an actual velocity process whose predictable compensator is

`q_t(w)|w|^(-d-sigma) dw dt`,
`q_t(w)=q_t(-w)`, `ell<=q_t(w)<=U`, `0<sigma<2`,             (1)

with no continuous velocity martingale part and zero symmetric-truncation
drift. The row may depend on the complete predictable history, including
the kinetic position `X_t=X_0+integral_0^t V_s ds`.

Let `chi in C_c^2(R^d)`, `0<=chi<=1`, be identically one on a fixed
neighborhood of a compact initial-velocity set K. Assume `V_0 in K`
almost surely, and let `r_*>0` be a uniform distance from K to the
complement of that neighborhood. It is NOT sufficient to put V_0
arbitrarily close to the outer boundary of `supp chi`.

The actual conditional stable maximal estimate is

`P(sup_(s<=h)|V_(T+s)-V_T|>r | F_T)<=C_(d,sigma) U h r^(-sigma)`
                                                                    (2)

at every stopping time T. A direct proof counts all marks larger than
r/2 and applies the square-martingale maximal inequality to the full
remaining original small marks. The latter have conditional bracket
at most `C U h r^(2-sigma)`. Evenness cancels the annular drift, so no
large-mark first moment is used, including when sigma<=1.

Consequently, for a sufficiently short fixed structural horizon
`T<=T_0(ell,U,d,sigma,r_*)`,

`integral_0^T E chi(V_t)dt >= T/2`.                         (3)

No stopping or killing is inserted into the original process in (3).

## 2. Localized Dynkin identity and its exact error scale

Fix a unit vector e and n>=2. Put
`C_n(v)=cos(n e dot v)` and `F_n=C_n^2`.
For the actual row at time t define

`B_(j,n)(t)=integral [1-cos(jn e dot w)] q_t(w) nu_sigma(dw)`.

This is an actual predictable coefficient, not a frozen reference.
The full isotropic lower and upper bounds give

`ell c_(d,sigma)(jn)^sigma <= B_(j,n)(t)
                         <= U c_(d,sigma)(jn)^sigma`.       (4)

Evenness removes the sine term. The exact generator identity is

`L_q(chi F_n)
  =-chi B_(2,n) F_n+(1/2)chi B_(2,n)+R_n`,                 (5)

where

`R_n=F_n L_q chi + integral [chi(v+w)-chi(v)]
                          [F_n(v+w)-F_n(v)] q_t(w)nu_sigma(dw)`.
                                                                    (6)

This is the full product formula, including the true receiving cutoff
values. The paired generator controls `L_q chi` uniformly by a constant
depending only on chi and the upper tuple. The cross term is absolutely
integrable and bounded by

`C integral_0^infinity min(r,1)min(nr,1) r^(-1-sigma)dr`.

Splitting at 1/n and 1 therefore proves

`|R_n|<=C_(chi,U,d,sigma) k_sigma(n)`,                      (7)

where

`k_sigma(n)=1` if `sigma<1`,
`k_1(n)=log(en)`,
`k_sigma(n)=n^(sigma-1)` if `sigma>1`.

All r>1 marks contribute a bounded term; they have not been discarded.
Dynkin's formula for the bounded smooth test `chi F_n` gives

`integral_0^T E[chi B_(2,n) F_n]dt
 =(1/2)integral_0^T E[chi B_(2,n)]dt
       +integral_0^T E R_n dt
       -[E(chi F_n)(V_T)-E(chi F_n)(V_0)]`.

Using (4), (7), and the bounded endpoint values yields

`integral_0^T E[chi(V_t)cos^2(n e dot V_t)]dt
 >= [ell/(2U)] integral_0^T E chi(V_t)dt
       -C n^(-sigma)[1+T k_sigma(n)]`.                    (8)

For `T<=1` the last error is at most `C rho_sigma(n)`, with

`rho_sigma(n)=n^(-sigma)` if `sigma<1`,
`rho_1(n)=log(en)/n`,
`rho_sigma(n)=1/n` if `sigma>1`.

In particular (3) implies the requested lower bound
`c T-C rho_sigma(n)` under the SAME actual evolved law. The constants
are independent of the phase derivatives of q, of n, and of any
source-field parameter alpha.

There is a time-integrated two-sign refinement. The identical product
calculation for `chi C_n` gives

`|integral_0^T E[chi B_(1,n) C_n]dt|
                      <=C[1+T k_sigma(n)]`.

Together with `cos^2<=|cos|`, (8), and (4), this bounds from below
both `integral E[chi(C_n)_+]` and `integral E[chi(C_n)_-]` by cT
for n sufficiently large at the fixed horizon. Thresholding at a
fixed small positive cosine level gives positive integrated mass
of both signs. This integrated conclusion alone is not used as a
pointwise-in-time variance estimate; the next section supplies that
stronger fact by an actual marked construction.

## 3. A scalar original channel gives two signs at each positive time

Now take d=1. This section requires neither periodicity of the row
nor stationarity of its law. Let `P_n=2pi/n` and reserve the even real
increment density

`J_n(w)=j_n 1_(P_n<|w|<2P_n)`,
`j_n=ell/[2(2P_n)^(1+sigma)]`.                             (9)

It lies below the actual original density in (1). Mark those original
jumps by independent uniform thinning with probability
`J_n(w)/(q_t(w)|w|^(-1-sigma))`. The phase law is unchanged. The flagged
channel has deterministic receiving-increment compensator `J_n(w)dw dt`
and rate

`a_n=2P_n j_n=a_0 n^sigma`, `a_0>0` structural.             (10)

Modulo `P_n`, its receiving velocity is Haar-uniform, independently of
the sending velocity: each of the two real increment intervals in (9)
has exactly one period of uniform length. This is a fact about the
actual receiving mark, not an independent replacement of its future.

Choose the positive inner phase arc `|nV mod 2pi|<=pi/6`, with
Haar mass `beta=1/6`. If the later velocity increment is at most
`delta/n`, where `delta=pi/6`, the final cosine is at least 1/2.
Use the analogous arc around pi for the negative sign.

Fix a small structural c_0>0 and put `h_n=c_0 n^(-sigma)`.
For a deterministic t>=h_n, count flagged original marks in
`[t-h_n,t-h_n/2]` landing in the chosen inner arc and whose actual
future velocity stays within delta/n of that true receiver until t.
By (2), after making c_0 small, the latter conditional probability
given the complete post-mark history is at least 3/4. Therefore the
expected successful count S is at least

`E S >= (3/4) beta a_n h_n/2`.                             (11)

The future event has NOT been compensated: its conditional probability
is bounded first after the real mark, and only the remaining predictable
birth observable is integrated against the exact flagged compensator.

Let N be the TOTAL flagged count in `[t-h_n,t]`. Its deterministic
intensity gives

`E[N(N-1)]=(a_n h_n)^2`.                                   (12)

This follows directly by compensating `2 integral N_(s-)dN_s` and
does not require independence of the residual future from the flags.
Since `S<=N`,

`P(S>=1)>=E S-E[N(N-1)]`.

Choose c_0 still smaller so `a_n h_n=a_0c_0<=3 beta/16`.
Equations (11)--(12) then give a structural constant p_0>0 such that

`P(cos(nV_t)>=1/2)>=p_0`,
`P(cos(nV_t)<=-1/2)>=p_0`, `t>=h_n`.                      (13)

No original later mark is deleted. A successful record simply supplies
a lower-bound event inside the original law. The argument is uniform
over all its predictable history-dependent rows satisfying (1).

## 4. Plateau localization and actual per-time variance

Retain the initial inner-plateau hypothesis of Section 1. Make the fixed
horizon T_0 small enough that (2) also gives

`P(sup_(s<=T_0)|V_s-V_0|>r_*)<=p_0/2`.

Subtract this one actual exit probability from each event in (13).
For every `h_n<=t<=T_0`,

`P(chi(V_t)=1, cos(nV_t)>=1/2)>=p_0/2`,
`P(chi(V_t)=1, cos(nV_t)<=-1/2)>=p_0/2`.                   (14)

In particular

`integral_0^T E[chi(V_t)cos^2(nV_t)]dt
                  >=(p_0/4)(T-h_n)_+`, `T<=T_0`.         (15)

This scalar marked refinement improves the asymptotic error in (8)
to `O(n^(-sigma))` at a fixed sufficiently short horizon.

It also gives a true pointwise-time variance input. If an actual
bounded row remainder e_t(v,w) has opposite signs of magnitude at
least d_0>0 on the two plateau events in (14), then for each such
t and w,

`Var(e_t(V_t,w)) >= p_0^2 d_0^2`.                          (16)

Indeed use two independent copies of the one-time original law in
`Var Z=(1/2)E(Z-Z')^2` and restrict to the two opposite event pairs.
No assumption on e outside these events is required. A uniform small
pointwise approximation error can be absorbed by reducing d_0.
Thus (16) is not obtained by incorrectly interchanging a time average
with a conditional variance.

## 5. Scope

The result controls an explicitly oscillatory observable on a fixed
velocity plateau. It is compatible with the inherited singular ordinary
velocity laws: positive mass of two fixed phase arcs is much weaker than
Lebesgue absolute continuity or a uniform density norm. It asserts no
spatial-only density and no two-color communication.

It is an original-law input for testing a proposed actual GMR remainder
bound. Applying it to a particular homogeneous future field still
requires that field's exact original equation, its actual selected row,
and a verified row-remainder estimate on the plateau. None of those
additional hypotheses is silently inferred here.
