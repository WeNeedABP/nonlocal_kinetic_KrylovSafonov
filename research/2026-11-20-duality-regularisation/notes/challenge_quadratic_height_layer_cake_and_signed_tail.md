# Native height tails, logarithmic overlap occupation, and the exact finite-tail current

Date: 20 November 2026. Author: `/root/native_challenge`.
Identifier: **HLC34**.
Status: exact finite-age classifier bound, its layer-cake integral,
and a signed original-tail identity. The observer-noise term is NOT
paid by the native height budget; weighted height moments remain
explicit. No strict tail/coarse comparison or target closure is claimed.

Inputs read completely: QFF34 **949ea65754b77b3dd9e5481fa1a77b6ed45585e1**,
FFD34 **73931ea9295ced3453f43d54e14657756b0ed325**, TQB34
**c3d2ed820c3360dcb24e187763db23c14d3377d8**, and exact prior SKR28 v2
**d6d1362764f835a282ded962c6af64925e17fe31**. The global height-pair
barrier is the same GAP34 input used in QFF. The present point is to
retain its actual height distribution instead of replacing every tail
probability separately by the first-moment Markov bound.

## 1. Actual height tails at the physical fine face

At one physical time let nu_i be the original passive live cohorts,
mu=nu_0+nu_1, with total mass at most one. Let H_i be their literal
native heights. Define the own-height tail measure

    q(m)=sum_i nu_i({H_i>m}).                       (H1)

For m>=m_*:=max(1,c0), alpha m<=1/16, the low-height cores have
kinetic separation greater than exp(-8m), exactly as in QFF/FFD.
For either of the declared stable or triangular stable observations,
the quadratic overlap M_h therefore satisfies

    M_h <= q(m)
       +C [h exp(8sigma m)
                +h^(1+sigma) exp(8sigma(1+sigma)m)]. (H2)

The right side comes from deleting the actual high-height source
mass and the two actual observer-noise tails. There is no Markov
inequality on q in H2. All constants are structural for the fixed
observer amplitude, and no phase density of nu_i is assumed.

## 2. Exact finite weighted layer cake

Fix 0<e<H, m0>=m_*, B>8sigma, and put

    L=(1/B)log(H/e),
    m(h)=m0+(1/B)log(H/h),
    gamma=1-8sigma/B>0,
    w(h)=(H/h)^delta,
    Y_i=(H_i-m0)_+.

Assume alpha(m0+L)<=1/16, so the SAME global pair barrier applies
at every level used. For 0<=delta<gamma, the exact tail integral is

    int_e^H w(h) q(m(h)) dh/h
      = B sum_i int_0^L exp(B delta s)nu_i(Y_i>s)ds
      = sum_i int [exp(B delta min(Y_i,L))-1]/delta dnu_i, (H3)

with continuous interpretation B min(Y_i,L) at delta=0. This is
ordinary layer cake under a finite positive measure, so atoms and
strict versus non-strict tail conventions cause no issue.

Substituting H2 and integrating the two noise powers gives

    int_e^H w M_h dh/h
      <= sum_i int [exp(B delta min(Y_i,L))-1]/delta dnu_i
       + C H exp(8sigma m0)/(gamma-delta)
       + C H^(1+sigma) exp(8sigma(1+sigma)m0)
                                     /[(1+sigma)gamma-delta]. (H4)

The omitted lower-end powers in the last two positive terms would
only improve this upper bound. In particular, at delta=0,

    int_e^H M_h dh/h
      <= B sum_i int (H_i-m0)_+ dnu_i
          + C_B [H exp(8sigma m0)
                  +H^(1+sigma)exp(8sigma(1+sigma)m0)]. (H5)

Thus the true unweighted logarithmic overlap occupation is bounded
by a first height moment plus an explicit observer-noise term. The
cruder substitution q(m)<=A_T/m before integration would falsely
suggest a logarithmic divergence of this particular estimate.

On the native law, sum_i integral H_i dnu_i<=A t+o_j at physical
time t (or its declared structural A_T version). Integrating the
first term of H5 over t in [0,T] consequently costs at most C A T^2
after j is taken first. The observer term costs C T times the displayed
H-dependent quantity. It is not an original source term, and no
comparison of that quantity with the actual coarse overlap is proved.

For delta>0, H3 is a TRUNCATED EXPONENTIAL height moment. The native
first-moment budget alone does not bound it uniformly by C A_T.
A safe but possibly expensive bound is

    [exp(B delta min(Y,L))-1]/delta
                   <= B exp(B delta L)Y.          (H6)

In particular one must not carry H5 into the weighted rectangle
without H3 or an independently proved stronger height-tail estimate.
All claims are at the actual finite fine face; no infinite-age
statement is made at a fixed alpha with possible positive raw overlap.

## 3. The complete physical finite-tail current, without a coefficient square substitution

Fix the observer K_h and its actual passive populations a_i=K_h*nu_i,
a=a0+a1, pi=a1/a. Let the residual tail kernel have even density

    k_(tail,z)(w)=(k_z(w)-lambda0) j_R(w)

against dw, where j_R is the positive scalar Gaussian-mixture tail
from SFG. Its total scalar mass is finite and comparable to R^-sigma.
For every w define on the SAME observed prior

    A_i^w(y)=K_h*[(k_.(w)-lambda0)nu_i](y),
    A^w=A_0^w+A_1^w,
    beta_w=A_1^w/A^w,
    C_w=A_1^w-pi A^w.                             (H7)

Every source is still the true physical sender. These ratios are
rate-biased posteriors, not a replacement Markov law. The exact
tested action of the residual tail is

    Tail(h)=int j_R(w)dw int dy
       { A^w(y)|pi(y+(0,w))-pi(y)|^2
                       -2C_w(y)[pi(y+(0,w))-pi(y)] }. (H8)

Indeed the two classifiers are pi^2 and (1-pi)^2; expanding their
actual receiving-minus-sending values gives H8. Evenness permits
equivalently pairing C_w with the symmetric second difference of pi,
but no derivative of k_z(w) is introduced.

Completing the square gives the exact equivalent formula

    Tail(h)=int j_R(w)dw int A^w(y)
        { [pi(y+(0,w))-beta_w(y)]^2
                            -[pi(y)-beta_w(y)]^2 }dy. (H9)

Thus the negative obstruction is a literal coefficient-information
term on the original observed carrier. It is not the generic
same-mark spatial coefficient square disproved by SDC32.

To display contrast and purity, write b_i=A_i^w/a_i where a_i>0,
and bbar=(1-pi)b0+pi b1. Then

    C_w=a pi(1-pi)(b1-b0),
    A^w=a bbar,
    Tail(h)>=-int j_R(w)dw int
               a pi^2(1-pi)^2 (b1-b0)^2/bbar.     (H10)

The original residual ellipticity gives bbar>=lambda/2 and
|b1-b0|<=Lambda-lambda. The common translation case b0=b1 has
exactly its positive common-channel action, as it should. Without
additional information, integrating the last bound still gives
-C R^-sigma M_h. Average smallness of M_h alone does not square
this bound: ambiguity can be concentrated on a small output set.

## 4. The precise remaining tail payment

With R(h)=varrho h^(1/sigma), H5 makes the unweighted bare tail loss
finite and separates a source-controlled O(varrho^-sigma A T^2)
part from a real observer-noise part. This is stronger than applying
the pointwise Markov tail bound before age integration, but it is not
the strict comparison required by TQB11. The noise term and the
truncated exponential height moment in the weighted case still need
an honest payment, possibly using the retained own-observer amplitude
action together with H8's full signed receiving square.

No generic absorption of H10 by that amplitude action is asserted.
No native inverse-height p is inserted into the tail rate; the older
small-p tail estimate belongs to a different binary-risk degree.
All physical initial/terminal faces, source exits and actual limit
orders in TQB remain separate obligations.
