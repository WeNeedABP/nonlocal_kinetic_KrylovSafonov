# An equivalent finite-horizon law with an exact Bessel matrix flux

Date: 2026-10-30. Derivation: `/root/matrix_source_trace`.
Actual-law and operator write-up: `/root/operational_clock_rectangle`.
Status: exact marked-law change and Bessel identities, subject to independent
audit. The resulting kernel is tempered at large marks; it is not asserted
to retain the original full stable lower bound. The intended use is AFTER
an immutable spatial bit has already been obtained on an actual law.

Inputs: the original Gaussian-variance marking of GTC/SLC, SDK's uniformly
positive Stein kernel, and PMP's exact matrix-potential factorization.
Use `alpha=sigma/2 in (0,1)` and actual Gaussian covariances.

## BMF1. Use original Gaussian variance marks, not transported common-clock marks

At a frozen row k(w), the original Gaussian variance Q has joint physical
jump compensator

    dt k_t(w) g_Q(w) dw c Q^(-1-alpha)dQ.                  (BMF1)

Its projected Q intensity is `a_k(Q)cQ^(-1-alpha)dQ`, where
`lambda<=a_k(Q)<=Lambda`, and its conditional endpoint law is
`k(w)g_Q(w)/a_k(Q)`. These are the original variance marks before the
row-dependent GTC tail map to the common q clock. Their construction on
an EXISTING law is already part of the marking argument: conditional on
an actual increment w, the posterior Q density is proportional to
`g_Q(w)Q^(-1-alpha)` and is independent of the row multiplier k(w).

Fix one R>0 and define

    chi_R(Q)=(1+Q/(alpha R^2)) exp(-Q/R^2).                (BMF2)

It is strictly positive and bounded, and it is larger than one for some
small positive Q. Thus this is an intensity change, not only thinning.
Near zero, `chi_R-1=O(Q/R^2)`. At infinity chi_R tends to zero. Hence

    integral_0^infinity |chi_R(Q)-1| Q^(-1-alpha)dQ<infinity,
    integral_0^infinity [chi_R log chi_R-chi_R+1]
                                    Q^(-1-alpha)dQ<infinity. (BMF3)

Both bounds scale as R^(-sigma) up to constants depending on alpha.
No finite inverse-entropy bound is asserted.

## BMF2. A strictly positive finite-horizon likelihood

Let N be the actual marked jump measure in BMF1, with compensator
nu_hat. On a fixed finite physical interval `[0,T]` define

    Z_T=exp{ integral log chi_R(Q) dN
                          -integral(chi_R(Q)-1)dnu_hat }. (BMF4)

This expression is finite and strictly positive almost surely. For small
Q, the sum of Q over actual variance marks is finite almost surely by its
finite compensator expectation; log chi_R=O(Q). There are only finitely
many marks Q>=1, each with a finite value. Thus the jump sum in BMF4 is
absolutely convergent. The compensator integral is bounded in absolute
value by a deterministic constant from BMF3 and the upper row bound.

Here is also a direct true-martingale justification. First restrict the
likelihood change to Q in `[1/n,n]`; it is the ordinary finite-intensity
marked-jump likelihood Z_T^(n), of expectation one. Under its changed
law the marked compensator is multiplied by chi_R on this range. The
usual finite-intensity calculation gives

    E[Z_T^(n) log Z_T^(n)]
      =E_changed integral_(Q in [1/n,n])
                         [chi_R log chi_R-chi_R+1]dnu_hat
      <=C_(T,R,lambda,Lambda,alpha).                     (BMF5)

The last bound is deterministic and uniform in n, because the actual
row in the compensator remains bounded by Lambda on every history.
The convex function `z log z-z+1` therefore makes these likelihoods
uniformly integrable. Their almost-sure limit is BMF4, so E Z_T=1 and
the convergence is in L1. The same argument on each time prefix makes
Z_t a true likelihood martingale.

Define the new law by `dP_tilde=Z_T dP` on the finite horizon. Since
Z_T is finite and strictly positive P-almost surely, the two path laws
are equivalent. Its new joint compensator is exactly

    dt chi_R(Q) k_t(w)g_Q(w)dw cQ^(-1-alpha)dQ.             (BMF6)

This follows from the finite marked Girsanov identity and the same
truncation argument. The usual symmetric truncated velocity drift remains
zero: the drift correction is an absolutely integrable odd function of
w, since k and g_Q are even and the truncation is symmetric. The pathwise
identity `dX=V dt` and the absence of a continuous physical martingale part
are preserved. The initial law is unchanged because the likelihood is a
martingale starting from one conditionally on the initial sigma field.

Consequently every already-established finite-horizon almost-sure statement
of the form `bit=b(t,X_t)` remains true under the new law, and a nontrivial
initial bit remains nontrivial. Quantitative small-alpha source budgets are
NOT transported through this change without a separate estimate. This is
why the change is made only after extracting the exact pathwise bit.

The physical receiving kernel is now

    K_tilde(w)=k_t(w)c integral_0^infinity
                        chi_R(Q)Q^(-1-alpha)g_Q(w)dQ.     (BMF7)

It has a stable upper bound, a structural local lower bound on each fixed
bounded jump range after R is fixed, and tempered large tails. The global
full-stable lower bound is not retained. All later uses of full-stable
large-jump gain must therefore be rechecked in this modified law.

## BMF3. The tail identity produces a Bessel observation exactly

The chosen multiplier has the elementary identity

    integral_r^infinity chi_R(Q)Q^(-1-alpha)dQ
                  =(1/alpha) r^(-alpha) exp(-r/R^2).     (BMF8)

Indeed its right side has derivative
`-Q^(-1-alpha)(1+Q/(alpha R^2))exp(-Q/R^2)` at Q=r, and tends to
zero at infinity. Thus the scalar potential kernel of PMP becomes

    J_(chi,R)(w)
       =c integral_0^infinity chi_R(Q)Q^(-alpha)
                                  integral_0^1g_(Qu)(w)du dQ
       =(c/alpha) integral_0^infinity
                         r^(-alpha)exp(-r/R^2)g_r(w)dr.   (BMF9)

Its mass and normalized Fourier transform are

    Z_R=(c/alpha)Gamma(1-alpha)R^(2-sigma),
    Psi_R=J_(chi,R)/Z_R,
    Fourier(Psi_R)(xi)
                 =(1+R^2|xi|^2/2)^(-(1-alpha)).           (BMF10)

The kernel is positive, isotropic, has all moments, and has covariance
`(1-alpha)R^2 I_d`. Formula BMF9 is finite as a locally integrable
kernel in every dimension and every order; there is no coarse divergence
of the full Riesz potential.

## BMF4. The whole modified generator has one positive matrix flux

Use the SDK matrix tau_(k,Q) with the same fixed structural construction
throughout the Q integral. Define N_(k,chi,R) by inserting chi_R(Q) into
the full Q integral in PMP4. The identical pointwise comparison gives

    lambda ell J_(chi,R) I_d
       <=N_(k,chi,R)<=Lambda L J_(chi,R) I_d.              (BMF11)

The whole modified generator, with no remainder channel, is exactly

    L_tilde,k phi(v)
             =(1/2) integral N_(k,chi,R)(w):D^2phi(v+w)dw.
                                                               (BMF12)

The absolute Fubini bound is now
`integral chi_R(Q)Q^(-alpha)dQ<infinity`. For any finite actual forward
population mu of this modified law, put `g=Psi_R *_v mu`. Averaging the
positive matrix kernels over its actual histories gives

    (partial_t+v.grad_x)mu
                =(Z_R/2) D_v^2:(A_R g),
    lambda ell I_d<=A_R<=Lambda L I_d,                   (BMF13)

with whatever actual zero-order source is retained in the population.
The displayed source-free version is for the whole probability law.
Neither Markovian replacement nor source-receiver symmetry was used.

## BMF5. The exact closed Bessel equation and its transport commutator

Write

    B_R=I-(R^2/2)Delta_v,
    gamma=1-alpha in (0,1).

Then `g=B_R^(-gamma)mu`, hence `mu=B_R^gamma g`, in distributions. The
commutator with kinetic transport T is exact:

    T B_R^gamma g
       =B_R^gamma T g
          +gamma R^2 sum_i partial_(x_i)partial_(v_i)
                                      B_R^(gamma-1)g.    (BMF14)

It follows directly by differentiating the Fourier multiplier
`(1+R^2|xi|^2/2)^gamma` in velocity frequency; it also holds by smooth
approximation for finite velocity measures. Combining BMF13--14 gives

    B_R^gamma T g
       +gamma R^2 sum_i partial_(x_i)partial_(v_i)B_R^(-alpha)g
                     =(Z_R/2) D_v^2:(A_R g).             (BMF15)

Equivalently,

    T g+gamma R^2 sum_i partial_(x_i)partial_(v_i)B_R^(-1)g
             =(Z_R/2)D_v^2:B_R^(-gamma)(A_R g).            (BMF16)

An actual source is transformed by the same indicated Bessel operator;
it is not dropped. These identities keep the unchanged physical time and
position. The mixed term in BMF15 or BMF16 is not optional.

## BMF6. What remains open

This gives an equivalent finite-horizon actual bit law with one exact
Bessel observation, a uniformly positive matrix flux, and no separate
large-Gaussian-variance remainder. It improves the algebraic interface
for entropy methods and supplies a concrete inverse observation operator.

It does not identify BMF15 as a local Brownian kinetic equation. Its time
and transport term acts through B_R^gamma, and removing that factor
introduces the exact mixed transport operator in BMF16. Neither its sign
nor its endpoint contribution is paid here. Full-phase absolute continuity
of g would imply base absolute continuity of mu, but such an estimate has
not been proved. The immutable-bit contradiction and the original exact
regularity target therefore remain unresolved.
