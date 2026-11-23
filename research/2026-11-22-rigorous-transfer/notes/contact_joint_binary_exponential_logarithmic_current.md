# Joint binary exponential completion and its finite logarithmic current

Date: 22 November 2026. Author: `/root/contact_envelope`.
Identifier: **JBE35**. Status: exact auxiliary current identities;
independent audit requested. No uniform kinetic Fisher reserve is claimed.

## 1. The base is the sum of the two actual weighted populations

Use the actual conservative DCC law and PGC caps:
`contact_pooled_cap_gray_height_and_all_exponential_sources.md`,
exact `d51f6af0382a6a33828fdc439d07c9addbe04fd8`.
For fixed beta>0 set g_i=exp(-beta f_i) and let

    P_i=K(g_i mu),   P=P_0+P_1,
    pi=P_0/P,   q=pi(1-pi),
    0<p<1/2,   a=1-2p,
    F(pi)=q^p,   R=P F(pi),   E=int R.               (J1)

K is the same actual Gaussian observation for all entries. Here P is
the SUM of the two weighted populations, not IBC's independently
conserved base. Consequently the total color Euler derivatives are

    T_0=F+(1-pi)F'=R[a/P+p/P_0],
    T_1=F-pi F'=R[a/P+p/P_1].                       (J2)

Both are positive and sum_i P_i T_i=R. Put phi_i=K^*T_i.
Completing an active height against only the term p R/P_i would omit
the base's dependence on that same height.

EXR35, exact `547b431c2e541c222dadbe87460b2e7190e91e4c`, proves the
pure exponential scalar completion and the independent-base
calibration. That source was reread in full. The calculation here
changes the functional's base and therefore keeps the TOTAL tests J2.
It is not a contradiction of EXR's different completion.

The related SRC34,
`../../2026-11-20-duality-regularisation/notes/root_small_power_renyi_cross_coercivity.md`,
exact `eeb2c3377312dadf832af70e8aef3509667c2b31`, and NWB31,
`../../2026-11-18-late-continuation/notes/native_weighted_brier_compatible_exponential_current.md`,
exact `56e5a7abd02430d8fe7b1b2e9c7132370c17b117`, were read in full
before freezing this note. Their channels/functionals and retained
source terms are different; neither is silently transferred here.

## 2. Full finite-mark logarithmic completion

For one receiving mark write y=beta(f_i'-f_i) and u=phi_i'/phi_i.
The exact scalar minimum is

    exp(-y)u-1+y>=log u,                            (J3)

with equality y=log u. This lower bound remains valid under the
actual cap restrictions on y. The nonnegative paired-curvature
reserve may also be retained.

The full source-completed product identity therefore yields

    (E')_physical >= Q_phi-beta C E
             +beta delta sum_i int g_i phi_i J_(f_i) dmu,         (J4)

where

    Q_phi=(1/2)sum_i int g_i phi_i dmu
                 int q_row(w) Delta_(Lw)^2(log phi_i) nu(dw).     (J5)

The scalar source bound uses PGC's inactive improvement and
sum_i int g_i phi_i dmu=E; bounding every cap's C term by C is already
sufficient. No exponential Doob row is introduced.
The original kinetic covariance derivative is separate from J4.

For any positive T, conditional Jensen under the actual source
kernel gives

    (K^*T)(z) log[(K^*T)(z+h)/(K^*T)(z)]
              >=K^*[T(.)log(T(.+h)/T(.))](z).       (J6)

The conditional probability is proportional to K(y-z)T(y)dy.
Multiplying J6 by the ACTUAL positive sender weight g_i q_row and
integrating gives an honest same-observer lower bound

    Q_phi>=Q_obs,

    Q_obs=(1/2)int sum_i N_i T_i
                         Delta_h^2 log T_i,
    N_i=K(q_row g_i mu),  A_i=N_i/P_i.              (J7)

The coefficients A_i retain their source arrays and lie in the
original row interval. Their equality is NOT assumed even though
both populations use the same source-level q_row.

At every fixed positive covariance and finite H,beta, g_i is bounded
above by one and below by exp(-beta H). Thus the Gaussian first
variations and their backprojections admit ordinary positive bounded
regularizations. The current is formed on paired annuli before its
full-tail interpretation. Each lower bound is used with the complete
original source pairing, never by subtracting infinite gains/losses.

## 3. An exact binary-channel identity

Define the affine-noised posterior

    omega_0=p+a pi,      omega_1=p+a(1-pi).           (J8)

Then P_i T_i=R omega_i. For a second output point, attach a prime to
its pi,omega,T. Direct algebra gives

    sum_i omega_i log(T_i'/T_i)
            =a KL((pi,1-pi)||(pi',1-pi'))
                         -KL(omega||omega').       (J9)

Indeed T_i=F omega_i/pi_i. The contribution log(F'/F)
is canceled exactly by the p-weighted part of
sum_i omega_i log(pi_i/pi_i'). This retains the same posterior at
both points, with no row replacement.

The binary symmetric channel pi -> omega=p(1,1)+a(pi,1-pi)
satisfies the sharp elementary comparison

              KL(omega||omega')<=a^2 KL(pi||pi').   (J10)

One proof is one-dimensional Bregman calculus. For a fixed first
argument, express KL(x||y) by its second-derivative integral in the
FIRST argument, with the second argument held fixed. The Bernoulli
entropy Hessian is 1/[x(1-x)], whereas that of the affine composition
is a^2/[omega_0(x)omega_1(x)]. Since

    omega_0 omega_1=p(1-p)+a^2 x(1-x)>=x(1-x),

the Hessian comparison is at most a^2. The Bregman integral proves
J10 in either orientation, including arbitrary positive endpoints.

Hence the bracket in J9 obeys

    a KL(pi||pi')-KL(omega||omega')
                          >=2ap KL(pi||pi')>=0.     (J11)

For a common observed coefficient A_0=A_1=A at this mark, J7
therefore retains a positive complete KL current. This includes a
constant source row. It is not asserted for arbitrary different A_i.

For general actual A_i, write

    Abar=omega_0 A_0+omega_1 A_1,
    L(pi)=log[T_0(pi)/T_1(pi)].

The EXACT oriented decomposition is

    sum_i omega_i A_i log(T_i'/T_i)
       =Abar[a KL(pi||pi')-KL(omega||omega')]
          +omega_0 omega_1(A_0-A_1)[L(pi')-L(pi)].   (J12)

The reverse shift has the same formula at its own receiver. J12
displays the genuine coefficient covariance which remains to be
estimated; a common sender row does not set it to zero after
conditioning on differently weighted source populations.

## 4. Local calibration and the rare-posterior limitation

For a constant local diffusion, the ordinary entropy Fisher
coefficient in the pi direction is -F''. Joint exponential
completion subtracts

    (F'')^2 pi(1-pi) F/(T_0 T_1).

Thus its remaining coefficient is

    -F'' d_p(pi),
    d_p(pi)=1+F'' pi(1-pi)F/(T_0T_1)
       = a pi(1-pi)/
          [p(1-p)+(1-2p)^2 pi(1-pi)].              (J13)

The identity follows from

    T_0T_1+F'' pi(1-pi)F=a F^2.

It is positive for 0<p<1/2 and pi in (0,1), but tends to zero at
either posterior boundary. At pi=1/2 it equals a. The loss of a
uniform Fisher fraction is REAL in this calibration, even though
the finite KL bracket J11 has a uniform positive coefficient.

For completeness, replacing the exponential by the untruncated
power-field completion with coefficient k/(k-1) gives the fraction

                    [k d_p(pi)-1]/(k-1).           (J14)

This is positive on a balanced posterior range for large enough k,
and can be negative near a rare posterior. The actual upper receiver
constraint and disjoint source geometry remain additional resources;
J14 is not a full FPC conclusion.

The source difference from independent-base completion is useful:
the same active height is completed against its entire Euler test,
and the finite observed logarithmic current has the exact channel
form J9. Nevertheless J12's coefficient covariance and J13's
rare-posterior copy deficit still prevent a claim of a uniform
kinetic entropy clock. No terminal fine-face or unrestricted Holder
conclusion is drawn.

