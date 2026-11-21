# DRP36 — The diagonal receiver resolvent and its fixed-terminal faces

21 November 2026. Author: `/root/direct_proof`.
**Auxiliary actual-law consequence of DCP36 and SRP36; audit requested.**
There is no unrestricted Hölder or normalized copy-current conclusion.

## 1. Exact inputs and conditional operator norm

Fix a terminal time T and a common receiving velocity centre z. Use the
actual full-row law of DCP36, with `r_s=(T-s)^(1/sigma)` and the genuine
finite common-receiver channel

    j_s^z(v)=c r_s^(-sigma)<(v-z)/r_s>^(-d-sigma),
    rho_s^z(u)=r_s^(-d)rho_0((u-z)/r_s).                  (D1)

The fixed bump rho_0 is bounded and compactly supported, and c obeys
the original lower-row legality bound. The inherited actual terminal
power gives DCP36's stopped-tail estimate

    E[int_S^T j_s^z(V_-)ds | F_S]<=kappa,
    kappa=C_diag c,                                    (D2)

for every honest S<T. D2 is uniform over the entrance state and z; it
does not tend uniformly to zero merely because T-S tends to zero.

Thin this channel further by a specified ORIGINAL-height sender w(H_-),
`0<w<=1`, and let N be the actual selected count. It is finite a.s.
Let K be SRP36's optional future marked-value operator

    (K Y)_t=E[sum_(t<s<T, s in N) Y_s | F_t].           (D3)

As in SRP36 v2, its domain consists of original-filtration-adapted
processes. Averaging the independent thinning variables first shows that
K preserves this original adaptedness. Actual post values therefore do
not depend on the auxiliary acceptance bit at the same physical jump.

For every bounded Y,

    |K Y|<=K|Y|<=kappa ||Y||_infinity.                  (D4)

This uses D2 and holds at every honest start. It replaces SRP36's bounded
pointwise-rate factorial estimate. The diagonal rate has no deterministic
integrable upper bound near T, so that former factorial estimate is NOT
being claimed here.

## 2. Bounded-reservoir self-completion

For a bounded increasing concave reservoir phi with `w=phi'`, `phi<=L`,
the actual receiving bound is

    Q0_t=(K H)_t<=phi(H_t)+A(T-t)+L kappa
                          <=C0:=L(1+kappa)+A(T-a).       (D5)

Set `Q_n=K^n Q0`. Then `0<=Q_n<=kappa^n C0`. For

    eta>=0,       eta kappa<1,                           (D6)

the Neumann series

    P=sum_(n>=0)eta^n Q_n,
    Hbar=H+eta P                                        (D7)

converges uniformly, has a càdlàg version, and obeys

    P=K Hbar,       0<=P<=C0/(1-eta kappa),       P_T=0.  (D8)

It is the unique bounded solution of `P=K H+eta K P`, by the contraction
in D4. All iterates refer to the same selected original marks and their
unchanged future, not to independent copies of a future law.

Let Bbar be the actual selected receiving rate of Hbar. The potential
identity gives

    dP=-Bbar dt+dM,
    dHbar <=(A-eta Bbar)dt+d(local martingale).          (D9)

The complete physical row and original decreasing height compensator
remain. The native lower trace is preserved by Hbar>=H, and the actual
terminal height is unchanged. The true Hbar_post, including P_post,
appears in Bbar. This is the same exact source as SRP36 S12--16.

The geometric-series condition has a real quantitative consequence:

    eta c <1/C_diag.                                   (D10)

Reducing c while increasing eta cannot produce an arbitrarily large
completed channel coefficient through this bound. No assertion is made
that the condition is necessary for every particular law, only that it
is required by this uniform norm construction.

## 3. Logarithmic sender: the second potential is still bounded

Let `w(h)=1/(1+h)` and assume a finite initial logarithmic moment. Write
`ell(h)=log(1+h)` and `delta=T-a`. DCP36 supplies

    Q0_t=(K H)_t<=2ell(H_t)+2A(T-t)+2kappa.             (D11)

SRP36's exact bounded-debit inequality

    ell(h')/(1+h)<=D1(h,h')+1

now gives, using D2 for the base count,

    (K ell(H))_t<=phi_1(H_t)+A(T-t)+kappa
                             <=1+A delta+kappa.          (D12)

No pointwise rate bound was used. Consequently

    Q1=K Q0
       <=2(1+A delta+kappa)+2A delta kappa+2kappa^2
       =:C1.                                            (D13)

Under the same restriction `eta kappa<1`, the series has the bound

    P_t<=2ell(H_t)+2A(T-t)+2kappa
                                   +eta C1/(1-eta kappa). (D14)

The tail after Q0 converges uniformly. The finite logarithmic entrance
moment makes P_a and its future receiving integral integrable. Hence D8's
fixed-point and terminal identities, D9's TRUE receiving source, and
uniqueness in the class `|P|<=C+C'ell(H)` hold exactly as in SRP36.

The original H may still require its original finite-mean component
localization for an optional first-height statement. D14 does not upgrade
an infinite original first moment merely by controlling the potential.

## 4. One parameter family, no artificial scale reset

For a fixed external parameter `(T,z)`, D7 is one adapted process over
`[a,T]`. The channel scale evolves inside its actual receiving rate.
There is no dyadic reset and no exponentially discounted resolvent term
`+eta P/h`. If eta or the centre is changed along one trajectory rather
than kept as a fixed parameter, that different construction needs its
own parameter terms.

On the standard canonical original path space, the coefficients, mark
disintegration and conditional future kernels can be taken measurably
in the external parameters. One concrete version is to define each
conditional potential at rational physical times and take right limits.
For each fixed parameter the class-D regularization supplies those
limits outside a null set; parameter Tonelli supplies a jointly
measurable version for almost every parameter. Uniform bounds D5 or
D14 justify local parameter integration. No single pathwise exceptional
set for all uncountably many `(T,z)` is required or asserted.

If necessary this statement is read on finite parameter boxes and then
exhausted. Null sets in z remain null for the output experiment because
its independent observation kernel is an ordinary positive density in
the output coordinates. A physical atom at z does not change that fact.

## 5. The true diagonal derivative fixes T

Let `F^T(t,y)` be any integrable quantity formed from the fixed-parameter
actual process above, with `z=y_v` kept fixed as part of the output.
Suppose its fixed-T physical-time identity has been established in weak
form with all its actual source and receiving terms. Set

    F(t,h,y)=F^(t+h)(t,y),       h>0.                    (D15)

Then the transformed weak derivative is exactly

    (partial_t-partial_h)F(t,h,y)
                              =partial_t F^T(t,y)|_(T=t+h). (D16)

This does not require a derivative of the conditional potential with
respect to T. To verify it, change variables `T=t+h` in a compactly
supported weak test. The vector `(1,-1)` in `(t,h)` is `(1,0)` in `(t,T)`.
Apply the fixed-T identity and integrate in T and y by Fubini. The same
change of variables retains its fine, coarse and physical-time faces.

Thus the original or completed source of a fixed-terminal potential can
enter an exact observer current on `h=T-t` without an omitted moving-scale
height drift. This statement does not assert that any chosen observer
current is valid; its fixed-T product/first-variation proof remains a
separate obligation, addressed by BHC36 for its stated Hellinger scope.

## 6. Output dependence and which old estimates remain legal

With `z=y_v`, a density of the form

    q_i(t,h,y)=E[g(Hbar_i,t^(t+h,y_v)) K_h(y-Z_i,t)]       (D17)

is generally not a convolution of an output-independent weighted
physical measure. It is legal to apply the original product formula at
each fixed output, with the actual height Hbar^(T,z). It is not legal to
differentiate that height as if it were independent of y.

In particular, a raw copy derivative that differentiates only the
explicit K_h remains the stated kernel derivative in the fixed-output
product identity. Gaussian posterior Hessian/covariance identities that
differentiate the whole q_i require additional output derivatives and
cannot simply be imported. The complete first variation and true exit
secants also remain part of the observer calculation.

Contact's balanced Hellinger KL identity uses only the reference measure
`mu_i K_h` and the bound `0<g<=1`. Algebraically it permits an
output-dependent feature. This is separate from a convolution score
identity and does not by itself pay the raw copy current or give a lower
bound for the selected source coefficient under its rare posterior.

## 7. The non-completed potential may be quantitatively preferable

DCP36/TRP36's ORIGINAL receiving potential `P0=K H` allows every finite
eta; it needs no condition D6. For a bounded reservoir its uniform bound
C0 gives at true receivers

    Hbar_post=H_post+eta(P0)_post<=H_post+eta C0.         (D18)

Thus its source can be compared with the augmented receiving height at
the explicit baseline cost `eta C0` per selected receiver. Its native
source comparison can also continue to use ORIGINAL receiving heights
directly, with no such subtraction, exactly as TRP36.

The completed version D9 pays the augmented receiver without that
baseline but has the restriction D10 and the resolvent entrance factor.
These are two different legal ledgers. Choosing between them requires
an actual quantitative current comparison; neither has been declared
automatically stronger for closing the target.

## Exact sources

- DCP36, `particle_fixed_centre_diagonal_receiving_clock_and_potential.md`,
  blob `0aaec6250a661941ad25659646083c50f81902da`; its archived TPD26
  proof and audit are listed there. D2 is an explicit input here.
- SRP36 v2, `direct_self_completed_receiver_potential.md`, blob
  `39e9e09b630260025d87780473b27827a26996c5`.
- TRP36 v2, `direct_terminal_receiver_potential_and_full_native_source.md`,
  blob `19d876c7db0a17efe92ba46e5e345efd0ce9a63a`; audit
  `cbda69429800de2378b7138f3338932836a859bf`.
- BHC36, `current_balanced_hellinger_physical_current_and_height_ledger.md`,
  blob `36d56d0cfcb04517bee2f14d2ddb11d382bf7fd4`, is a separate candidate
  current interface, not a proof supplied by the present operator argument.

Fixed authorized window: 2026-11-21 07:31:32--17:31:32 UTC.
