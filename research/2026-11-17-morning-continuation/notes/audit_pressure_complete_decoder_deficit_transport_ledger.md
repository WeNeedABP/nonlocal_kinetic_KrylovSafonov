# A complete decoder-deficit transport ledger with literal reset counts

Date: 2026-11-17 UTC. Author: /root/audit_pressure.
Identifier: **DFT27**, version 1.
Status: complete auxiliary identity and quantitative weak-current bound;
independent audit requested.

BFM27 identifies the positive COMPLETE Fourier sum supplied by native
bit fidelity. This note writes its exact physical transport identity,
including the actual marked-reset source when the homogeneous count is
retained. The deficit pays every fixed test and fixed polynomial velocity
weight. It does not pay derivatives of the decoder or a moving high
frequency test. No fixed-age communication theorem is claimed.

## 1. Actual ordinary cohort and nonnegative deficit

Work on a fixed interval J=[t0,t1] after all original births. Use one
complete conservative natural law (X,V,I), with I immutable, S=2I-1,
and normalized mass one. Its full generator is

    A_t=V.grad_X+L_q^g,
    Q(t,X,V,w)=q(t,X,V,w)g(V+w)/g(V),
    q(w)=q(-w), lambda<=q<=Lambda,
    g(v)=c<v>^(-D-sigma).

All full natural drift, small marks and receiving tails remain. A genuine
marked constant-rate reset component a_* eta(dv') is available when
Section 4 is used; N_t counts just this component since t0. No Markov
uniqueness or independence of N from the phase path is assumed.

Let H(t,x) be a real spatial decoder with |H|<=1, where x=PX. At a
classical stage take H C1 in time and smooth in space. The fixed-noise
posterior decoders of BFM may be used whenever their fixed-width weak
derivatives have been justified; see Section 5. Define

    d_t(omega)=1-S H(t,PX_t) in [0,2],
    d_H(t)=E d_t,
    D_H(t;phi)=E[d_t phi(t,X_t,V_t)].                    (DFT1)

Thus D_H is a NONNEGATIVE phase measure even when its test phi has
either sign. Its velocity marginal is exactly the BFM deficit measure.
For the same posterior decoder H=F_epsilon of BFM1,

    d_H(t)=4 B_epsilon(t).                              (DFT2)

No alternative prior is used in either identity.

## 2. Exact full physical transport balance

Put

    T H(t,X,V)=partial_t H(t,PX)+PV.grad_x H(t,PX).

For every legitimate deterministic test phi(t,X,V), the product formula
and the fact that velocity jumps do not change H give

    d/dt D_H(t;phi)
       =D_H(t;partial_t phi+A_t phi)
                         -E[S phi(t,X_t,V_t) T H(t,X_t,V_t)]. (DFT3)

This follows equally by subtracting the forward identity for
E[S H phi] from the uncolored forward identity for E[phi]. The full
velocity collision operator commutes with multiplication by H at its
actual sender X; there is no receiving-prior replacement and no
coefficient derivative. The derivative of H is retained inside the
displayed signed transport pairing.

For zeta in C_c^1(J), integration by parts gives

    int_J zeta E[S phi T H]dt
      =int_J zeta D_H(partial_t phi+A_t phi)dt
                         +int_J zeta' D_H(phi)dt.       (DFT4)

The signs include the time face correctly. For noncompactly supported
zeta, retain minus the endpoint value [zeta D_H(phi)] in this formula.
No total-variation estimate for the time derivative of D_H is implied.

For a FIXED bounded Cb2 velocity function f,

    |L_q^g f|<=C_f

uniformly over the full natural row, by the paired small-mark bound
and uniform large-mark rate in NRS/PFM. Consequently

    |int_J zeta E[S f(V) T H]dt|
         <=C_f int_J (|zeta|+|zeta'|)d_H(t)dt.          (DFT5)

The constant includes ||f||_infinity and does not depend on the
decoder's spatial frequency count or observation width. The left side
is one COMPLETE signed block, not a sum of absolute per-mode currents.

## 3. Weighted deficits and polynomial tests

Assume a structural natural moment

    sup_(t in J) E<V_t>^p<=M_p,       p>0.

For every 0<=q<p, Holder and 0<=d_t<=2 give

    E[d_t <V_t>^q]
       <=2^(q/p) M_p^(q/p) d_H(t)^(1-q/p).             (DFT6)

No independence of the deficit and velocity is used. In particular,
for p>2 the COMPLETE BFM sum approximates the uncolored affine Gram
matrix with error at most C M_p^(2/p) d_H^(1-2/p), in operator norm.
This is a matrix moment consequence of the nonnegative deficit,
not positivity of any individual Fourier velocity measure.

If a fixed velocity test f satisfies

    |f(v)|+|L_q^g f(v)|<=C_f <v>^q,

then DFT4 and DFT6 give

    |int_J zeta E[S f(V) T H]dt|
      <=C_(f,p) M_p^(q/p)
            int_J (|zeta|+|zeta'|) d_H(t)^(1-q/p)dt.   (DFT7)

This includes affine and quadratic velocity tests at the corresponding
strict moment margins, using the full natural drift/square bounds.
Cutoffs may be removed using a higher available moment. If instead
phi=chi(t,PX)f(V), its fixed spatial derivative adds one velocity
factor; use q+1<p to pay that term. Compact smooth phase tests can
also be handled directly by their globally bounded full generator.
Test norms remain part of the constant.

## 4. The actual count-weighted source is paid, with no independence

Define the counted deficit using the SAME H,

    D_H^N(t;phi)=E[(1+N_t)d_t phi(t,X_t,V_t)].

The count is not frozen. At a flagged reset the extra unit in 1+N_t
multiplies the POST-reset test. Since X and I do not jump there,
the exact product formula gives

    d/dt D_H^N(t;phi)
       =D_H^N(partial_t phi+A_t phi)
        -E[(1+N_t)S phi T H]+a_* D_H^B(t;phi),         (DFT8)

where the literal instantaneous receiving deficit is

    D_H^B(t;phi)
      =int [1-S H(t,PX)] phi(t,X,v')
                         mu_t^(X,I)(dX,dI) eta(dv').   (DFT9)

This receiver has exactly the same spatial/color marginal. For a
velocity-only test f,

    D_H^B(t;f)=d_H(t) int f(v')eta(dv').                (DFT10)

Thus the source in the count-weighted block is itself paid by the
same raw-position deficit, including its true receiving velocity.
There is no missing negative refit, changed label, or later-source
substitution in this linear measure identity.

Integrating DFT8 against zeta gives the count analogue of DFT4 with
the ADDITIONAL term a_* int zeta D_H^B(phi)dt on its right side.
This sign follows from the post-reset product increment and includes
the jump cross term between the count and phi.

For example, if r>1 and q>=0 satisfy

    theta=1-1/r-q/p>0,

then Holder with three factors, the genuine Poisson count moment,
and the p-th velocity moment give

    E[(1+N_t)d_t <V_t>^q]
       <=C_(r,p,J,a_*) M_p^(q/p) d_H(t)^theta.         (DFT11)

The count may be correlated with both V and d_t. Its deterministic
intensity supplies the count moment, not a factorization of the
expectation. Combining DFT8--11 yields the corresponding fixed-test
counted signed-current bound with exponent theta, plus the explicitly
paid source d_H eta(f). The bound also holds with the stronger actual
counted deficit on its right when that is directly available from NLA.

## 5. Fixed-width justification and the complete logarithmic budget

For H=F_epsilon, first work at a fixed positive observation width and
fixed native smooth stage. The ordinary cohort has no source entering
J. Its kernel moment equations differentiate the copied color densities
in time. Positive Student kernels make their posterior locally smooth.
Where a uniform derivative bound is needed to integrate the extra
posterior convolution, BAM's fixed-width conditional first-moment
bound supplies it after the already allowed fixed dimension choice.
This gives an admissible H in DFT3, or it can first be smoothed in time
with the same bounded range and passed at fixed width. The moment
estimates justify the displayed localizations. No zero-width derivative
is asserted.

Suppose on one declared original cohort the complete native budget is

    int_(z0)^L int_J B_(exp(-z))(t)dt dz<=C0            (DFT12)

for every L in the available width window. For a fixed bounded f and
fixed zeta, DFT5 implies the frequency-count-free estimate

    (1/(L-z0)) int_(z0)^L
       |int_J zeta E[S f(V) T F_(exp(-z))]dt| dz
        <=C_(f,zeta) C0/(L-z0).                      (DFT13)

All tests and weights here are the SAME fixed objects throughout the
width average. For a polynomial test with exponent q<p, Holder in
(t,z) and DFT7 give a bound of order

    C (L-z0)^(-(1-q/p)).                              (DFT14)

For the counted identity use theta from DFT11; its normalized width
average is O((L-z0)^(-theta)), while the literal source has the stronger
O((L-z0)^(-1)) bound. The constants also include the fixed interval
length and C0 to the appropriate power. This uses the complete width
budget, not a pointwise-in-time selected fine face.

These statements may be applied before the native limit or, with the
actual NRS/RGL realization and its justified fixed-width decoders,
after it. They identify a weak signed-current consequence of the
actual nearbit. They do not bound the absolute variation of T F.

## 6. The precise remaining obligation

At each width BFM's finite Fourier polynomial represents this SAME
decoder-weighted measure. DFT keeps that block together and therefore
does not incur a coefficient l1 norm or the number of Fourier modes.
Its gain, however, is against FIXED velocity/phase tests. A test which
depends on grad F_epsilon, on an unbounded frequency, or on a rough
moving conditional center has its own derivative/generator norms.
Those norms cannot be suppressed by citing DFT13.

In the zero-deficit graph limit, DFT is compatible with the two colors'
common forward equation. It is not yet a coercive renormalization or
an inversion of transport on a Borel decoder. The remaining action is
to pair this complete signed block with a dynamically justified test
whose norms or adverse temporal primitive are controlled; no such
general test is constructed here.

Sources read: BFM27 v1, 39a1ff4cade45301f1fdc73e7da96d0ac794f923,
for the exact nonnegative sum deficit and literal receiver; NRS27 v1,
583ed9a90d7b500a2c45f8335e213ff59512fdad, for actual marked paths;
RGL27 v2, b3b40494fff2b22ac458bd0d1bffb3608d5ab0ff, and NML v2,
4e3c82f3e99140dcb5623cce6f500514d923e758, for full natural moments;
BAM27 v1, 411ff2a60d1f636cd59959d7b51bb281222bd43a, for fixed-width
posterior moments; PFM27 v1, 9fcdd85a97f805e670c945fbc02c61395c7ac308,
and NVR26 v2, 3201ef28484914371134c38004d526e36dec8ffa, for complete
bounded-test and polynomial drift/square bounds. The transport
subtraction, marked post-reset source, and width averaging above are
derived here. No derivative of a rough limiting coefficient is used.
