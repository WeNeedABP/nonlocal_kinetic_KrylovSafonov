# An actual source pays the final writing step into a bounded spatial band

Date: 2026-10-29. Author: `/root/receiver_trace`.
Status: new analytic actual-source lemma; author checked, independent
audit requested. This does not sum unrestricted repeated Fourier words.

Exact inputs read in full:

* ODP, `trace_one_interaction_dense_packet_occupation.md`,
  `637fa8ff9f02ca6f852b2c0bf39610112dd2f008`, for the exact Duhamel
  convention, full-mark Jensen inequality, and early-source split.
* CPG, `trace_continuous_packet_spacetime_fourier_gain.md`,
  `5933342a3db130864381b9b01d020f9b7f76faea`, especially CPG2 and
  its original PTC premise.

## ASW1. Statement with the actual source and fixed packet weight explicit

Let `(X_s,V_s)` be an actual kinetic law with the original stable bounds
of CPG, in any dimension. Let `0<beta<1` be its PTC projection exponent.
Let `C_s` be a jointly measurable complex random variable at each time,
with

    sup_(0<=s<=b) E|C_s|^2 <= A < infinity.

No martingale property of `C` is needed here. Crucially `C_s` is fixed
as the Fourier variables vary. Put

    F(s,k,eta)=E[C_s exp(i(k.X_s+eta.V_s))].

For `K>=1`, set `F_K(s,k,eta)=1_(|k|<=K)F(s,k,eta)`. Let `T` be
ODP1's exact Fourier Duhamel operator for any deterministic jointly
measurable row family `Gamma_(s,w)` with

    ||Gamma_(s,w)||_TV<=epsilon<a0,
    q=epsilon/a0<1,

and all ODP reality/evenness assumptions. The source law need not have
these rows: only its original PTC bound is used. The Fourier measures
may have arbitrary spatial and velocity support and arbitrary time
and mark dependence.

Then on every buffered interval `J=[a,b]`, `a>0`,

    int_J int_(R^d) |(T F_K)(t,xi,0)|^2 dxi dt
                     <= C q epsilon A K^d.             (ASW1.1)

The constant depends on the structural constants of both the source
law and the Duhamel operator and on `a,b,d,sigma`, but not on any
Fourier support, its complexity, or initial phase density or moments.
In particular `TF_K` has a real spatial L2 inverse Fourier transform
in spacetime.

This replaces the free-before-interaction damping in ODP by an actual
source with a velocity projection power. It pays arbitrary earlier
actual history, provided the spatial frequency entering that source
is restricted to a fixed bounded band.

## ASW2. Uniform velocity-line Morrey estimate

For `s>=a/2`, PTC and CPG2 imply, uniformly in a unit vector `e`, a
spatial frequency `k`, a velocity-frequency offset `m`, and an interval
`I` of length `L>=1`,

    int_I |F(s,k,m+y e)|^2 dy <= C A L^(1-beta).         (ASW2.1)

Indeed apply CPG2 with `U=e.V_s` and the SAME random variable `C_s`,
retaining the common random phase `k.X_s+m.V_s`. All correlations
are allowed. Uniformity of PTC in `e` permits `e=xi/|xi|` later, after
the output frequency `xi` is fixed. An arbitrary `y`-dependent
readout with merely bounded L2 norm would not satisfy this argument.
Also `|F|^2<=A` everywhere by Cauchy--Schwarz.

Let `p=1+sigma`, `R>=1`, and `M=R^(1/p)`. A dyadic decomposition
of `y>=0`, using ASW2.1 on `[0,M]` and then on
`[2^j M,2^(j+1)M]`, gives

    int_0^infinity exp[-c(y/M)^p] min(y^2|w|^2,1)
                    |F(s,k,m+y e)|^2 dy
       <= C A M^(1-beta) min(M^2|w|^2,1).             (ASW2.2)

For `M|w|<=1`, bound the multiplier on the j-th interval by
`C 2^(2j)M^2|w|^2`; for `M|w|>=1`, use one. The extra factors
`2^(j(1-beta))` from ASW2.1 are absorbed by
`exp[-c 2^(jp)]`. Thus the constant is uniform in every shift and
every packet size.

## ASW3. Jensen and the exact target-time Jacobian

The full first-interaction positive measure in ODP3 has mass at most
`q`. Therefore

    |TF_K(t,xi,0)|^2
      <= q int_0^t ds int nu(dw) P(s,t;xi,0)
          (1-cos((t-s)xi.w))
          int 1_(|xi+n|<=K)
            |F(s,xi+n,(t-s)xi+m)|^2 |Gamma_(s,w)|(dn dm).
                                                            (ASW3.1)

All subsequent integrals are nonnegative, so Tonelli applies before
their finiteness is proved. Write `h=t-s`. For `s<a/2` and `t>=a`,
the fixed positive free-after interval gives
`P<=exp(-c_a|xi|^sigma)`. Dropping the spatial-band indicator and
using `|F|^2<=A`, the integral in `xi,h` is at most
`C A min(|w|^2,1)`, exactly as in ODP3.

For `s>=a/2` and `|xi|=R>1`, put `e=xi/R` and `y=hR`. Then

    P(s,t;xi,0)=exp(-c h^p R^sigma)=exp(-c y^p/R),
    dh=dy/R.

Apply ASW2.2 to `k=xi+n` and extend `y` to all nonnegative values.
For each fixed `xi,n,m,w`, the target-time integral is bounded by

    C A R^(-1) R^((1-beta)/p)
                       min(|w|^2 R^(2/p),1)
      = C A M^(-(sigma+beta)) min(|w|^2 M^2,1).       (ASW3.2)

This keeps the target-time variable through the entire source
estimate. The gain comes from `dh=dy/R`; a single selected terminal
time or a supremum over the source velocity frequency would lose it.

For `0<|w|<=1`, direct maximization in `M>=1` gives

    sup M^(-(sigma+beta)) min(|w|^2 M^2,1)
                      <= |w|^min(sigma+beta,2).        (ASW3.3)

If `sigma+beta<2`, the maximum is at `M=1/|w|`; if it is greater
than or equal to two, the low endpoint gives `|w|^2`. There is no
logarithmic loss at equality. For `|w|>=1`, the supremum is at most
one. The region `|xi|<=1` is bounded directly by
`C A min(|w|^2,1)`.

Finally, for every `n`, the set `|xi+n|<=K` has volume `C_d K^d`.
Thus the complete `xi,h` integral for a fixed late source time and
fixed `w,n,m` is at most

    C A K^d min(|w|^min(sigma+beta,2),1).              (ASW3.4)

This estimate is uniform in both Fourier shifts. Their possible
dependence on time and on the mark therefore causes no interchange
problem.

## ASW4. Full marks, and the precise remaining repeated-word issue

Since `beta>0` and `sigma<2`,

    min(sigma+beta,2)>sigma.

Consequently the radial small-mark integral in ASW3.4 is finite:

    int_0^1 r^(min(sigma+beta,2)-sigma-1)dr < infinity.

Large marks have finite stable mass. Integrate ASW3.1, use
ASW3.4 and `||Gamma_(s,w)||_TV<=epsilon`, and integrate source time
over `[0,b]`. This proves ASW1.1, including every original mark.

For a sharp original deficit weight `C_s=I-U(s,Z_s)`, a uniform
`E|C_s|^2<=C alpha` gives the corresponding `C alpha K^d` bound.
It uses the actual-law Schur inequality with that fixed live weight,
not a changed compensator or a frequency-dependent decoder.

The dependence on `K^d` is explicit and is not uniform as `K` tends
to infinity. Thus the result cannot be applied to the entire actual
characteristic by merely removing the spatial cutoff. Nor does it
assert that the signed individual iterates `T^r F0` are actual-law
characteristics with the PTC property. A repeated-word proof still
has to control the cumulative spatial-frequency changes, or supply
a different summable source envelope. The new lemma pays the
velocity retuning in the FINAL step into a bounded source band;
it does not pay unrestricted earlier spatial writing.
