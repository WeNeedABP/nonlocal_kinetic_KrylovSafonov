# A low-height cutoff removes the infinite center face but leaves a signed level term

Date: 2026-11-06. Author: `/root/receiving_pressure`.
Abbreviation: GLC.

Claim status: **WRITTEN EXACT-IDENTITY AND SIGN CALIBRATION;
independent audit requested.** This identifies the remaining cutoff
term and does not give a native overlap or propagation estimate.

## 1. Legitimate finite-center localization

Use the smooth finite-index setting and probability prior of GSE,
`receiving_geometry_legendre_seed_and_fan_debit.md`, blob
`06bdaf1ca54f9c327258cdac046fa8ce08570b3a`. The nonnegative relative
field is e, with mean-coordinate free energy Phi. Let
`a=2b/theta`, `J=det Sigma`, and `A` be the actual joint center drift
in GCF7--9, `receiving_geometry_gibbs_center_cofactor_balance.md`,
blob `0d16a2ed6474a7bb97a476bedd7ea19bf88a5cf1`.

In center coordinates put

    Phi_tilde(t,x,c)=Phi(t,x,beta(t,x,c)).

The exact conservative joint derivative satisfies

    (partial_t+beta dot grad_x+A dot grad_c)Phi_tilde
                     =E_pi[T e]-Sigma:Phi_xu.                (GLC1)

Let psi be smooth on the nonnegative height axis and vanish for
heights above a fixed finite M. ESC,
`receiving_geometry_entropy_sublevel_center_compactness.md`, blob
`257e9b75407b57c2b7f24c2a29c465e8529ed6be`, bounds all centers with
`Phi_tilde<=M` by one fixed `C_M`, independently of source derivatives
or the native index. Thus the following exact identity can be
integrated over all centers using a cutoff equal to one on `B_(C_M)`:

    partial_t[J psi(Phi_tilde)]
       +div_x[J beta psi(Phi_tilde)]
       +div_c[J A psi(Phi_tilde)]
       =J psi'(Phi_tilde)[E_pi T e-Sigma:Phi_xu].             (GLC2)

There is no surviving center-at-infinity face in THIS localized
identity. The genuine height-level contribution on the right has
not vanished. Spatial and time faces are also retained under any
subsequent integration. Changing variables `u=beta` in (GLC2) gives
the same fixed-mean formula, with `J dc=a^(-d)du`.

For native relative fields, `T e=T h-m'` and the exact source remains
`T h+L_k h`. Hence the expectation in (GLC1)--2 retains both the
original collision mean and the full actual minimum increment.
Essential source bounds are used only in the full spacetime or
ballistic-fan conventions justified in GSP/GSE.

## 2. The explicit height-level term has no favorable sign

At fixed mean coordinates, the exact equation is

    (T_u+Sigma:D_xD_u)Phi=E_pi T e,
    T_u=partial_t+u dot grad_x.

The ordinary chain rule therefore gives

    (T_u+Sigma:D_xD_u)psi(Phi)
       =psi'(Phi)E_pi T e
         +psi''(Phi) grad_x Phi dot Sigma grad_u Phi.        (GLC3)

The covariance is positive definite, but the last product pairs two
different gradients. It is not a nonnegative square. For instance,
a smooth approximation to `min(Phi,M)` retains, in the sharp limit,
the level contribution

    -delta_(Phi=M) grad_x Phi dot Sigma grad_u Phi.

No assertion about multiplication of rough limiting measures is
needed here: (GLC3) is first an exact smooth finite-index identity,
and the sharp expression only describes its formal level-set sign.
One may keep a fixed smooth cutoff throughout.

ESC bounds Sigma and `grad_u Phi=2b(c-u)` on the cutoff's support.
It does not bound the spatial gradient or change the sign of the
product in (GLC3). Thus finite center localization does not create
a comparison principle for this mixed-derivative equation.

## 3. An actual bounded-source calibration of both signs

Work in one dimension with any fixed `0<sigma<1`, a constant even
stable row, and a smooth even probability prior in `(-1,1)`. Choose
b sufficiently small compared with theta that, for the constant
field, `Phi_uu=theta/Sigma-2b>0`. Since the constant-field Phi is
even, its derivative is then positive at any fixed small mean
`u_*>0`. This mean and all Gibbs parameters are fixed.

Let `t_*=1/2`, take `E_0>=2`, and define

    h_N^pm(t,x,v)
        =E_0 +/- N^(-sigma)sin(N[x-(t-t_*)v]).               (GLC4)

The fields are globally bounded and smooth, with `T h_N^pm=0`.
Their full original stable collision has magnitude at most
`c_sigma N^(-sigma)|N(t-t_*)|^sigma<=C_sigma` on `[0,1]`.
Thus their original forcing is uniformly bounded, including all
receiving tails.

At the interior source `(t_*,0)`, the entire velocity fiber is the
constant `E_0`; consequently `L h_N^pm=0` there. All Gibbs moments,
inverse centers, and mean derivatives coincide with their fixed
constant-field values. Differentiation of the variational height
in the spatial variable gives

    Phi_x(t_*,0,u_*)=E_pi h_x^pm=+/- N^(1-sigma).

It follows that

    Phi_x Sigma Phi_u(t_*,0,u_*)
                     =+/- N^(1-sigma) Sigma_0 Phi_(0,u)(u_*).
                                                               (GLC5)

The coefficient on the right is fixed and strictly positive. The
level coefficient can therefore have either sign and arbitrarily
large magnitude at a fixed bounded height, while the instantaneous
transport and collision both vanish. A scalar minimum subtraction
only shifts the free energy by a time function and does not affect
these spatial or mean derivatives.

This is a sign and instantaneous-size calibration, not a claim of
unbounded integrated signed debit. As in FGR/GAV, the complete signed
identities retain cancellations. The fields are not complementary
sharp native failure profiles.

## 4. Remaining exact obligation

The infinite-center localization issue on a fixed entropy sublevel
is resolved by ESC and (GLC2). Propagation still requires a bound for
the combined original collision, mixed flux, and actual height-level
terms with their signs preserved. Declaring the level contribution
nonnegative from covariance positivity, or discarding it after
localizing the center, would not supply that bound.
