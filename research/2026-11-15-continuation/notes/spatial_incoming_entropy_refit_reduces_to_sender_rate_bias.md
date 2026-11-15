# Incoming entropy refit reduces to a sender rate-bias defect

Date: 2026-11-15 UTC. Author: /root/spatial_trace.
Abbreviation: **RBI**, version 1.
Status: new exact finite-rate entropy balance and cutoff-uniform native
payment; independent audit requested. The sender rate-bias defect and
the remaining FCL signed-current absorption are open.

FCL makes the ordinary receiving posterior legitimate at each positive
physical cutoff. This note compares that receiving refit with an
entropy entirely at the actual SENDER. The cross term in this comparison
is paid by the complete native Bellman curvature: its rate-bias score
is even in the original physical mark, despite the non-even natural
row. This is a genuine modulus-free payment, not a bound by the total
cutoff jump rate.

## 1. Exact finite-rate priors and two different biased means

Keep all FCL data: fixed native j, physical cutoff delta>0, literal
original B_i sources, hidden bounded shear e, the actual q^(g_e)
cutoff continuation, observed (s,T), and O=(Y,C). Work in free observed
coordinates when writing transport equations. For brevity suppress the
cohort labels and time in formulas; all final brackets retain them.

Let mu be the actual latent joint law in (e,O), m its ordinary observed
marginal, and

    p_i=eta+(1-2eta)P_i^(e,delta),     0<eta<=1/4,
    u_i(O)=E[p_i|O],
    c_e(O,w)=1_(|w|>delta)q(r,Y_x+(T-r)e,Y_v-e,w)
                                      g(Y_v+w)/g(Y_v).

The symbol eta here is the entropy floor, not the original velocity
receiver. Both p_i and u_i lie in [eta,1-eta]. Define at the SENDER

    cbar(O,w)=E[c_e(O,w)|O],
    a_i^0(O,w)=E[c_e(O,w)p_i|O]/cbar(O,w),
    a_i^+(O,w)=E[c_e(O,w)p_(i,+)|O]/cbar(O,w).       (RBI1)

The + is the literal physical receiving mark on the SAME latent path.
The ordinary receiver is u_i^+=u_i(O+ell_(r,w)), with the deterministic
free-coordinate shift ell_(r,w)=(-rw,w,0). It is defined against the
incoming measure by FCL20. None of a_i^0,a_i^+,u_i^+ is identified
with another.

Write the full sender jump measure as

    dJ=m_r(dO)cbar(r,O,w)nu(dw)dr,

and include its original source/shear/anchor averages whenever brackets
are used below. Every remaining physical mark |w|>delta is included.

## 2. Positive entropies and the exact balance

Use d(a|b)=a log(a/b)-a+b. Define

    In_delta = <int dJ sum_i d(a_i^+|u_i^+)>,
    Out_delta= <int dJ sum_i d(a_i^0|u_i)>,

    Native_delta=<int mu c_e sum_i d(p_(i,+)|p_i)nu dr>,
    Averaged_delta=<int dJ sum_i d(a_i^+|a_i^0)>,
    Diss_delta=Native_delta-Averaged_delta>=0.       (RBI2)

Joint convexity of scalar relative entropy proves the last sign under
the conditional probability with density c_e/cbar. It is valid for
these two upper-cost coordinates without a sum-to-one assumption.

The ordinary conditional entropy defect at a physical time is

    V(r)=E sum_i d(p_i|u_i)>=0.                     (RBI3)

For each cohort the exact identity, and then its source average, is

    In_delta+Diss_delta+<V(s)>
       =Out_delta+<V(T)>+Cross_delta+Loss_delta,     (RBI4)

where

    Cross_delta=<int dJ sum_i (a_i^+-a_i^0)
                                      log(a_i^0/u_i)>,
    Loss_delta=(1-2eta)<E int_s^T sum_i
                          log(p_i/u_i)J_delta(P_i)dr>.          (RBI5)

All terms are finite at fixed delta,eta. In particular RBI4 retains
both time faces and the complete incoming measure.

Here is a direct derivation. Set phi(x)=x log x-x and

    H_native(r)=E sum_i phi(p_i),
    H_observed(r)=int m_r sum_i phi(u_i).

Their difference is V(r). FCL9 and the jump chain rule give

    H_native'=int mu c_e sum_i d(p_(i,+)|p_i)nu
                 -(1-2eta)E sum_i log(p_i)J_delta(P_i).

FCL19's vector-measure equation, whose outgoing weighted term is
p_(i,+), gives

    H_observed'=int dJ sum_i
          [d(a_i^+|u_i)-d(a_i^+|u_i^+)]
                 -(1-2eta)E sum_i log(u_i)J_delta(P_i).         (RBI6)

No spatial derivative of the posterior is used. The scalar identity

    d(a^+|u)=d(a^0|u)+d(a^+|a^0)
                              +(a^+-a^0)log(a^0/u)             (RBI7)

then proves RBI4 after subtraction and integration. The signs of the
positive Diss_delta and the birth face in RBI4 are essential.

## 3. The rate-bias score is original-even and uniformly bounded

At a fixed ordinary sender O, the receiving ground ratio is common to
every hidden e. It therefore cancels from a_i^0. If

    q_e^orig(w)=q(r,Y_x+(T-r)e,Y_v-e,w),

then

    a_i^0(w)=E[q_e^orig(w)p_i|O]/E[q_e^orig(w)|O].

Every q_e^orig is even in w. Thus a_i^0, and hence

    ell_i(O,w)=log(a_i^0(O,w)/u_i(O)),

are EVEN in the original physical increment. Structural ellipticity
also gives

    lambda/Lambda <=a_i^0/u_i<=Lambda/lambda,
    |ell_i|<=log(Lambda/lambda).                    (RBI8)

The bounds are independent of delta,eta,noise scale, posterior density,
and individual native derivatives. Conditional versions can be chosen
jointly measurable and even by integrating the same regular conditional
latent law against the even original multipliers. No receiving symmetry
of the natural row is asserted.

Use RBI1 to rewrite the cross term as

    Cross_delta=<int mu int c_e(w) Delta_w p_i ell_i(O,w)nu dw dr>

summed over i. Pair w and -w BEFORE estimating. Since
q_e^orig ell_i is an even bounded signed original multiplier,

    Cross_delta=(1/2)<int mu int q_e^orig(w)ell_i(O,w)
                                             D_g p_i(w)nu dw dr>,

and therefore

    |Cross_delta|<=C_R <int(A_(g_e,>|delta|)P_0
                                      +A_(g_e,>|delta|)P_1)dr>
                         <=C_R d_delta.             (RBI9)

The D_g expression in Y coordinates is exactly the original
D_(g_e) expression after inverse shear. This is why the paid native
curvature applies at the actual sender. The arbitrary ordinary
posterior in ell_i introduces no spatial derivative and no inverse
small-mark power.

## 4. The loss and terminal conditional entropy are paid

The native clipping range gives
|log(p_i/u_i)|<=L_eta=log((1-eta)/eta). FCL10 consequently pays

    |Loss_delta|<=C_R L_eta d_delta.                (RBI10)

No bound on a spatial density of the loss measure is needed; at this
finite-rate stage its actual loss is J_delta(P_i)dr.

At the terminal anchor let h_i be FCL's observable clipped harmonic
vector. The conditional Bregman projection identity is exact:

    E sum_i d(p_i|h_i)
       =V(T)+int m_T sum_i d(u_i|h_i).

Both right-side terms are nonnegative. FCL's ACTUAL raw fine face
therefore gives, with
Delta_delta=d+C_(j,R)M delta^((2-sigma)/2),

    <V(T)><=C_R L_eta Delta_delta.                  (RBI11)

Also d_delta<=C_R Delta_delta. Combining RBI4 and RBI9--11 yields
the cutoff-uniform incoming-refit bound

    In_delta+Diss_delta+<V(s)>
        <=Out_delta+C_R(1+L_eta)Delta_delta.         (RBI12)

In particular In_delta<=Out_delta plus a native vanishing error at
the same legal FCL/BPE schedules. BPE additionally bounds Native_delta,
and thus Diss_delta, by C_R ell(d_delta), but that extra estimate is
not needed to prove RBI12.

## 5. What the remaining sender defect means

Out_delta uses only the ordinary sender conditional law and its
physical row. It is the generalized entropy of the rate-biased
native costs a_i^0 relative to the ordinary native means u_i.
If the two coordinates were the exact immutable bit and its complement,
it would be exactly the instantaneous information supplied by a
physical mark about that bit under the ONE-TIME observed prior.

It is not automatically bounded by the full-history filtering entropy.
The latter conditions on all past observations and retains the source
classifier, while the ordinary prior in RBI1 conditions only on the
current (Y,C), with s,T revealed. These are different priors. Nor does
the conditional-Jensen bound on physical increments control Out_delta:
the latter weights sender values themselves before a jump.

When c_e is independent of hidden e conditional on O, a_i^0=u_i and
Out_delta=0. RBI12 then pays the ENTIRE incoming entropy refit by
native data, uniformly in physical cutoff. For a general original row,
Out_delta is the remaining genuine same-sender rate/cost covariance.
No smallness of that covariance is proved here.

RBI12 is therefore useful in an attempted FCL27 proof: an incoming
entropy defect can be replaced by this explicit sender-only defect
with a paid error, while keeping all positive dissipation and the
birth face. It does not by itself absorb FCL's signed uncolored row
current or bound Out_delta by its positive reference Bregman term.
Those are still required before any target conclusion.

## Exact sources and provenance

- FCL v1, `spatial_finite_rate_hidden_shear_entropy_ledger_and_native_limit.md`,
  `c660ddcf041cbbd39a7383a1761c5e98a535857f`; fresh lag audit
  `540c85143c4e219538c165671a4916a602a68ec5`: exact ordinary/incoming
  trace, vector-measure equation, literal sources and raw fine bound.
- BPE v1 `1ac81b413e41d63945a4085f73d8ab642060fa73`: complete
  coordinate entropy, clipping contraction and conditional Jensen.
- EGB v1 `a02cad54e21abbcb7efa8b671d65d4f724f5f842`: exact e-ground
  Bellman work and original source comparison.

The parent requested a genuine native receiving-refit test. The balance
RBI4 and especially the even bounded score payment RBI8--9 were derived
here. This is a new paid part of that test; the final sender covariance
and the complete signed-current gate are deliberately retained. Fixed
window: 2026-11-15 14:37:22 UTC to 2026-11-16 00:37:22 UTC.
