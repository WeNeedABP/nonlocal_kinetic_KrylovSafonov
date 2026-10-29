# The sparse spatial Fourier Holder class in every dimension

Date: 2026-10-29. Author: `/root/receiver_trace`.
Status: complete dimensional extension candidate; author checked,
independent audit requested. This remains a restricted coefficient class.

Dependencies, read in full:

* BCS, `trace_bounded_copy_spectrum_uniform_occupation.md`,
  `9787c61555d466c8384379df896b0bb8ee569412`.
* SCH, `trace_sparse_spectrum_holder_class.md`,
  `58f34d7791c9500987326f5bbebd7ad78efa8765`.
* Their root audits and the original-realization audit
  `binary_sparse_holder_realization_audit.md`,
  `d9125a09b74b8338531952ed0978aafaba0ffe2d`.

The only substantive dimension-dependent change is the spatial lattice
count. All source assumptions and global-extension restrictions of SCH
are retained, not weakened.

## SDH1. Statement

Fix d>=1, 0<sigma<2, a0>epsilon>0 and a positive integer D.
For an odd base B and an integer vector k define

    ell_(B,d)(k)=sum_(l=1)^d ell_B(k_l).

For each coefficient permit one scalar kappa>0 and one orthogonal
matrix U. Let Gamma_(t,w) be a jointly measurable finite complex
measure on R^d times R^d, with total variation at most epsilon,
the reality symmetry under (n,m)->(-n,-m), and mark evenness
Gamma_(t,-w)=Gamma_(t,w). Require

    supp Gamma_(t,w) subset
       {(kappa U k,m): k in Z^d, ell_(B,d)(k)<=D,
                                               m in R^d}. (SDH1.1)

Then k=a0+int exp(i(n.x+m.v))Gamma is a globally defined even
stable multiplier between a0-epsilon and a0+epsilon.
No radial separation, velocity-frequency bound, time regularity,
or finite number of Fourier modes is required.

Let gamma>0 be GFD4's structural averaged spatial-characteristic
exponent for this dimension and these stable bounds. Put

    q=epsilon/a0,
    qbar=2q/(1+q),
    r_D=qbar^(1/(2D)),
    S_B(r_D)=sum_(j=-(B-1)/2)^((B-1)/2) r_D^|j|.

Choose one finite odd B with

    B^(gamma/2)>S_B(r_D)^d.                            (SDH1.2)

It is enough to require B^(gamma/2)>[(1+r_D)/(1-r_D)]^d,
so a finite structural choice exists. B may thereafter be fixed.

BCS1's actual-law existence and uniqueness, uniform real spatial L2
occupation on every buffered positive-time interval, and uniform
spatial Fourier tails hold in R^d, uniformly in kappa, U, all
Fourier data and every initial phase probability.

For the original classical problem, require a SUPPLIED global
extension of the form SDH1.1 that agrees almost everywhere with
the original equation kernel, exactly as in SCH1. Then SCH1.2's
Euclidean interior Holder estimate holds in this dimension, with
constants depending only on (d,sigma,a0,epsilon,D,B). The full
receiving strip, essential source norm and classical hypotheses
of the authoritative problem are unchanged. The added Fourier
extension is an explicit proper-class premise.

## SDH2. Every changed Fourier and word interface

The isotropic stable exponent is c_(d,sigma)|eta|^sigma. The exact
free plane-wave identity, complex variation kernel and contraction
in BCS2 therefore hold unchanged with dot products. The accepted
rate is at most epsilon c_(d,sigma)|eta|^sigma. The finite-mark/
finite-frequency interlacing construction, stable moment estimates,
bounded smooth-test convergence and deterministic-time uniqueness
argument in BCS3 work in R^(2d) without a new hypothesis.

Coordinatewise balanced carrying proves that ell_(B,d) is the
minimum number of signed coordinate power vectors +/-B^j e_l
whose sum is k. It is subadditive. Write kappa=kappa0 B^a with
1<=kappa0<B. Splitting each coordinate at exponent zero gives a
high lattice vector kappa0 U h of total word cost at most D,
and a low vector with Euclidean norm at most its coordinate l1
norm, at most kappa0 D/B<=D. Orthogonality preserves this bound.
After r accepted shifts, every prefix has high part of word cost
at most Dr and low-part norm at most Dr. Thus BCS4.2 becomes

    |xi_l|>=[dist(xi,A_(Dr))-Dr]_+,
    A_s={kappa0 U h:ell_(B,d)(h)<=s}.                   (SDH2.1)

For each free flight, project eta+u xi onto xi/|xi|. Its norm is
at least the absolute projected affine scalar. The one-dimensional
minimum used in SSL3 therefore proves

    int_0^Delta |eta+u xi|^sigma du
       >=|xi|^sigma Delta^(1+sigma)/[2^sigma(1+sigma)]

in every dimension. The case xi=0 is trivial. Summing free lengths
and reserving the same fixed damping fraction yields BCS4.3.
No dimension-dependent convexity assertion about |.|^sigma is used.

The distance-to-lattice upper sum and the geometric-series estimate
in BCS5 then give

    |f(t,xi,0)|<=C sum_(h in Z^d) r_D^(ell_(B,d)(h))
       exp[-c|xi-kappa0 U h|^(sigma/(1+sigma))].         (SDH2.2)

The low-remainder term is still Dr, so its proof and constants
change only by the fixed dimension-dependent stable normalization.

## SDH3. The exact lattice count and uniform tails

GFD4 and the geometric mean with the square of SDH2.2 reduce the
Fourier integral to

    sum_(h in Z^d) r_D^(ell_(B,d)(h))
                                      (1+|h|)^(-gamma/2). (SDH3.1)

Indeed the translated stretched exponential has every polynomial
moment, and its integral against (1+|xi|)^(-gamma/2) is at most
C(1+|kappa0 U h|)^(-gamma/2)<=C(1+|h|)^(-gamma/2).

If the largest nonzero balanced digit level across all coordinates
is j, at least one coordinate has absolute value at least B^j/2.
Thus |h|>=B^j/2. The exact total digit weight of this level is

    S_B(r_D)^(d(j+1))-S_B(r_D)^(dj)
                   =[S_B(r_D)^d-1]S_B(r_D)^(dj).

The series in SDH3.1 converges under SDH1.2. Real Euclidean
Plancherel gives the stated spatial occupation density and L2 bound.
For uniform Fourier tails, split the lattice at |h|<=H. These
finitely many centers kappa0 U h all have norm at most BH,
independently of U and kappa0. Their translated exponential tails
are uniform; the remaining full integrals are bounded by the tail
of SDH3.1. This proves the uniformity needed for limiting laws,
not merely bounded total L2 norms.

## SDH4. Every changed classical and communication interface

The original kinetic dilation multiplies the spatial lattice factor
by r^(1+sigma), leaves U and the digit degree unchanged, scales
velocity frequencies by r, and multiplies Fourier coefficients by
unit phases. Translations, Galilean changes and position reflection
preserve the class; reflection can be absorbed into U. Mark-only
replacement by a0 sets Gamma to zero and likewise preserves it.

SCH3's conditional L2 weak closure uses the convex dual functional
sup_phi[2int phi dmu-int phi^2] on (u,y) in J_tau times R^d.
Its proof is dimension independent. SCH4 uses anisotropic spatial
cylinders

    s<t<t0,       |x-x0|<r^(1+sigma),

with normalized (d+1)-dimensional volume. These differentiate
Lebesgue measure for the dilation weights (sigma,1+sigma,...,1+sigma).
Stable maximal confinement applies to Euclidean velocity balls;
choose tau small enough for its same probability bound. The buffered
conditional small-set estimate is still sqrt(H_tau |E|), so tagged
full phase support and the spatial-density-cylinder contradiction
apply verbatim. Phase occupation density is not assumed.

Finally STF, STE, DSC1--3, OCM's original-classical compact tests,
the finite-proposal phase-density null-set payment, and OLU already
hold in every dimension. SCH5--6 therefore use them with no changed
order of limits or new source premise. Keep the supplied global
Fourier extension, cut only small MARKS to a0, pass occupation bounds
before relaxed controls lose their representation, complete each
fixed-alpha law, and only then take the original-law spatial-tag
limit. The contradiction proves the stated proper-class estimate.

The unrestricted kernel class still need not admit SDH1.1. This
extension changes the dimensional scope of the new sufficient class;
it does not remove its frequency or absolute-variation hypotheses.
