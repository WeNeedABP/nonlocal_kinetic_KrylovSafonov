# A normalized harmonic ground family removes the native loss from the sender-current ledger

Date: 2026-11-15 UTC. Author: /root/spatial_trace.
Abbreviation: **HPC**, version 1.
Status: exact native harmonic-family reduction; independent audit requested.
The reference-row sender-current estimate is not proved.

## 1. Keep the literal law and replace the test pair before deriving the ledger

Fix exactly FCL's native classical stage, positive physical cutoff
delta, original literal sources B_I, bounded auxiliary shear e, and
whole-prefix ground weight rho_e at the source. Keep the SAME common
future reward Y and original uncontrolled physical row q.

Define its actual harmonic value under the e-ground law,

    u^e(r,z)=E_(r,z)^(q^(g_e),delta)Y,
    u_0^e=u^e,       u_1^e=1-u^e,
    p_i=eta+(1-2eta)u_i^e.                                  (HPC1)

Before the reward strip this vector is harmonic under the ACTUAL
uncontrolled law. In particular p_0+p_1=1 and dp_i=dM_i.
The reference field remains the original zero-ground harmonic value,

    h_0=eta+(1-2eta)U_delta(r,X-(T-r)e,V+e),       h_1=1-h_0.

No reference path law is substituted for the original actual path.
No term in an already derived unbounded generator is replaced by a
small pointwise error: the identity below is derived afresh for HPC1.

The zero control belongs to the original Bellman control class.
Hence, pointwise at every starting state,

    u_i^e<=P_i^(e,delta).                                    (HPC2)

For either immutable source color I the literal own-bit cost of
u^e is therefore at most the already paid FCL/EGB source cost d_delta.
On its complete actual future the same bound follows from harmonicity
of u_I, or from the conditional Bellman budget. No changed source,
color renewal, or receiver law is introduced.

## 2. The complete native entropy has the same logarithmic budget

Let c_e be the actual natural row from SLC and define

    N_delta=<E int_s^T int c_e sum_i d(p_(i,+)|p_i)nu dr>,
    d(a|b)=a log(a/b)-a+b.

The scalar martingale chain rule gives exactly

    N_delta=<E sum_i p_i(T)log p_i(T)
                       -sum_i p_i(s)log p_i(s)>.

Write H_bin for binary entropy. Since all coordinates are clipped,

    N_delta<=<H_bin(eta+(1-2eta)u_I(s))-H_bin(eta)>
             <=<H_bin(u_I(s))>
             <=d_delta log(e M_R/d_delta).                   (HPC3)

The middle inequality is elementary: the entropy of the exclusive-or
of two independent Bernoulli variables is at most their joint entropy.
Equivalently it follows from the binary-entropy formula directly.
The last inequality is Jensen together with
H_bin(x)<=x log(e/x). If d_delta=0, the right side is interpreted as zero.

Thus the entropy bound is uniform in eta, delta and native stage
apart from the already stated source error. It does not require a
Bellman loss term or a separate estimate for its logarithmic weight.

## 3. Exact source/fine faces and sender-current balance

The source common-field floor in GSL/FCL is unchanged. At each source
the new normalized vector differs from the clipped correct bit vector
by at most 2(1-2eta)u_I^e, which is paid by HPC2. The relative entropy
is Lipschitz in its first clipped probability with constant C L_eta.
Consequently the same coarse face satisfies

    <D_raw(s)>=c_0-C_R L_eta Delta_delta.                     (HPC4)

Here D_raw=E sum_i d(p_i|h_i),
L_eta=log((1-eta)/eta), and
Delta_delta=d+C_(j,R)M delta^((2-sigma)/2), as in FCL.

The terminal h fine face is literally the one already proved in FCL.
The terminal native own-bit expectation of u^e is at most d_delta.
For two clipped binary probabilities, relative entropy to h is bounded
by C L_eta times the sum of the native and reference own-bit errors.
One can verify this by first varying the native probability from the
clipped bit vector, using its C L_eta derivative bound, and then
evaluating that bit vector against h. Therefore

    <D_raw(T)><=C_R L_eta Delta_delta.                        (HPC5)

No regularity or convergence of a conditional posterior is used.

With R_i=h_(i,+)/h_i and Psi(R)=R-1-log R, define J_H, C_log and X
exactly as in SLC, now using HPC1:

    J_H=<E int d_ref sum_i p_i Psi(R_i)nu dr>,
    C_log=<E int(c_e-d_ref)sum_i p_i log R_i nu dr>,
    X=<E int c_e sum_i Delta p_i log R_i nu dr>.

The direct product calculation in SLC now yields the simpler identity

    <D_raw(T)-D_raw(s)>=N_delta+J_H-C_log-X.                  (HPC6)

There is NO native K term, because both actual coordinates are
harmonic. All actual and reference receiving coefficients remain
in their original places.

The NHC mixed-jump inequality and bounded actual/reference row ratio
give, for every fixed theta in (0,1),

    |X|<=theta J_H+C_(R,theta)(1+L_eta)N_delta.

Combining HPC3--6 gives

    c_0+(1-theta)J_H
       <=C_log+C_(R,theta)[(1+L_eta)
                    d_delta log(e M_R/d_delta)
                              +L_eta Delta_delta].          (HPC7)

Thus the same legal schedules L_eta=O(alpha^(-p)), p<1, remain
available in the fixed-stage cutoff order. The exact unpaid quantity
is still the sender logarithmic row defect; the normalization has
not secretly removed it.

## 4. Both signs of the full parameter curvature are now paid

At a fixed actual physical state (r,z), u^e is ONE fixed-control
expectation, rather than a supremum. Apply the fixed-control portion
of GPC1--7 with zero control. For every nonnegative bounded even
auxiliary parameter multiplier a and every parameter cutoff epsilon,

    |L_(a,epsilon)^(g(v+dot)) u_i^e|
                          <=C min(u_i^e,1-u_i^e).            (HPC8)

Choose a successively as the indicators of the positive and negative
sets of the centered ground increment. Sending epsilon to zero gives

    int |D_(g(v+dot))u_i(e,w)|nu(dw)
                          <=C min(u_i^e,1-u_i^e)
                          <=C P_I^(e,delta).                (HPC9)

The full positive parameter curvature is now paid as well as the
negative curvature. The large-tail bound comes from the COMPLETE
terminal Student convolution in the fixed-control representation,
not from an invalid polynomial likelihood moment.

Likewise, for k=1,2,

    |D_e^k u_i^e|<=C min(u_i^e,1-u_i^e)<=C P_I^(e,delta).     (HPC10)

These derivatives and parameter generators hold at the SAME original
physical state/path. They integrate linearly against the literal
source and full future weights by HPC2 and conditional harmonicity.
The constants are uniform in the physical and parameter cutoffs.
They do not assert analogous bounds for physical x or v derivatives.

If beta_I denotes the exact cost vector with beta_(I,I)=0 and
beta_(I,1-I)=1, then E_i=u_i^e-beta_(I,i) obeys

    sum_i |E_i|+sum_i |grad_e E_i|<=C P_I^e.

Together with the exact source-prefix score |grad_e log W_r^e|<=C,
this also gives

    sum_i |grad_e(W_r^e E_i)|<=C W_r^e P_I^e.                 (HPC11)

Thus the native error and its likelihood score can be differentiated
together without paying an order-one bit contribution. This is an
actual same-state statement; the pure-bit weight, sheared harmonic
field, and anchor faces remain additional terms.

## 5. Exact remaining limits

HPC is a simplification of the already valid SLC reduction, with a
stronger auxiliary parameter input. It does not assert that the old
upper-pair C_log can be replaced termwise by the new one at full
small-mark activity. The complete ledger has instead been rederived.

The ACTUAL q(r,z,w) part of the fixed-offset auxiliary integration
can use HPC9--11 without a positive-curvature ambiguity. The
REFERENCE q(r,Y,w) depends on the sheared state and still has no
uniform derivative. GPC's true-anchor domain and nearly pinched
boundary layer also remain. No fixed-observation phase derivative
or posterior density bound follows from HPC10.

A structural timewise bound
C_log<=(1-vartheta)J_H+C D_raw+small, or SLC's stricter integrated
sector bound, would suffice with the appropriate source/fine faces.
Neither is proved here. The unrestricted mathematical target remains
unresolved.

## Inputs and provenance

- FCL v1: c660ddcf041cbbd39a7383a1761c5e98a535857f.
- EGB v1: a02cad54e21abbcb7efa8b671d65d4f724f5f842.
- SLC v1: b7d11f600e71b2d5593631cb3abecae6321cd117.
- EGLP v2: 77029d4a3a9b56b062ee4f79836d209a49244a86.
- GPC v1: cccfb9bf65ab8da2851fd49f3b1b103db8136fc8.
- NHC v2: 4f7a5da76af683eb3959ffb61adc3c0e83a65302.

The fresh harmonic-family ledger and full absolute parameter-curvature
consequence were derived by /root/spatial_trace. /root/lag_flux
suggested explicitly differentiating the native error together with
the source-prefix weight, as used in HPC11. The identity uses no
new published theorem or alternate process.

Saved through the GitHub connector after the local execution
environment became unavailable. No local write is claimed.
Fixed deadline: 2026-11-16 00:37:22 UTC.
