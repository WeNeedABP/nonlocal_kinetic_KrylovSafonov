# A native receiving reserve in the full joint hinge floor

Date: 23 November 2026 UTC. Author: `/root/repository_history`.
Identifier: **JBR37**.
Status: proved old-pair clock payment by the genuine joint floor;
independent audit requested. No complete current closure is asserted.

## 1. Exact sources and retained quantity

Use HPE37, exact `988fa0496328671ae425faede1f9ee56f8c767c1`;
HCC37, exact `cdac4e0e23ff24d79836323b9d8d1a80bf60df68`; and
HAC37, `root_hinge_aligned_receiver_ambiguity_clock.md`, exact
`a519455de178afb51eb9ef19d1f56b64e1583ed1`.
These sources were read in full. HAC pays its old-pair clock with
the retained height curvature J. Here the SAME aligned receiver
also pays such a clock with HCC's full nonnegative joint Bregman
floor, leaving the height-curvature source untouched.

Fix an actual Gaussian observer N, time t, old minimizing decision
theta(y), and the balanced pair Pi_N of HPE. Let

    p_i(z_i,y)=(1-h_i(z_i)/L-s_i theta(y))_+>0,
    s_0=1, s_1=-1,
    D_joint(z,y,w)=sum_i B_+(x_i',x_i),
    B_N=int mu(dz)int K_N(y-z)dy int D_joint(z,y,w)nu(dw). (J1)

Here x_i=1-h_i(z)/L-s_i theta(y), while the TRUE receiving raw
hinge is

    x_i'=1-h_i(z+(0,w))/L-s_i theta(y+(0,w))            (J2)

in current physical coordinates. The corresponding common free
coordinates use L_t w, as in HCC. The genuine constant physical
floor contributes a B_N. Its full small and large stable marks
are retained. No frozen-height decision reserve is substituted.

## 2. A strong receiver is visible in the joint Bregman itself

HCC's exact threshold-crossing identity gives, at an active sender,

    B_+(x_i',p_i)
      =(x_i',+-p_i)^2+2p_i(-x_i')_+
      >=2p_i(h_i(z_i+(0,w))/L-2)_+.                    (J3)

The last inequality uses only |theta(y+(0,w))|<=1. In particular
it retains the actual shifted decision; it does not replace it by
theta(y) or by a decision for another covariance.

Use HAC's Gaussian regression coordinates

    lambda=-Sigma_xv/Sigma_xx,
    kappa=(Sigma_vv-Sigma_xv^2/Sigma_xx)^(-1/2),
    u_i=y_v+lambda(y_x-x_i),
    score_i=kappa(u_i-v_i).                            (J4)

The scalar covariance blocks multiply I_d. For R>=1 set r=R/kappa
and receive at velocity u_i+Z, using the SAME Student vector Z of
width r in both slots. Their receiving velocity difference is
-lambda(x_1-x_0), independently of Z. Native NCF therefore gives

    h_0(x_0,u_0+Z)+h_1(x_1,u_1+Z)>=B_H(d_lambda),
    d_lambda=(|lambda(x_1-x_0)|^8
                   +|x_1-x_0|^(8/(1+sigma)))^(1/8).    (J5)

The common nonnegative buffer only improves the native f-height
bound. The two shifted decisions in J2 generally differ, but J3
uses only their genuine bounds. Summing J3 divided by its positive
sender amplitude yields

    sum_i B_+(x_i',p_i)/p_i
                 >=2[B_H(d_lambda)/L-4]_+.            (J6)

This is a native receiver statement. Joint convexity alone did not
supply a pure decision reserve; J5 is the extra information used.

## 3. Integrating the aligned receivers into the physical floor

Let B0>4L with B0<=H, and let E be any subset of the actual pair
space satisfying

    |score_0|,|score_1|<=R,
    B_H(d_lambda)>=B0.                                (J7)

The Student density of the physical mark
w_i=u_i+Z-v_i is dominated, uniformly on this packet, by

    density(w_i)<=C r^sigma |w_i|^(-d-sigma).           (J8)

Indeed |u_i-v_i|<=r, and comparison of 1+|w_i-(u_i-v_i)|/r
with 1+|w_i|/r proves the global density bound. It includes
every receiving velocity, including the Student tail.

Integrate J6 over Pi_N restricted to E and over the common Z.
Use J8 and the full pair's exact one-slot marginals. Since the
integrands B_+ are nonnegative, dropping the pair restriction
only increases each resulting physical integral. The factors
p_i cancel against the marginal k p_i mu. Thus

    [2(B0-4L)/L] Pi_N(E)
       <=C(R/kappa)^sigma B_N,

or equivalently

    int_E kappa^sigma dPi_N
                 <=[C L R^sigma/(B0-4L)] B_N.         (J9)

There is no inverse sender-amplitude constant. Division by p_i
was only on active pairs and canceled exactly on integration.
The restricted pair has smaller, not equal, marginals; this is
the inequality used above. The right side is the actual FULL
joint Bregman floor, including inactive receiving births.

For any chi>=0, the same calculation gives

    int_E kappa^sigma(1+|score_0|+|score_1|)^chi dPi_N
             <=[C L R^(sigma+chi)/(B0-4L)] B_N.        (J10)

No portion of the separate positive source
`(2delta_src/L)int(J_0+J_1)dPi_N` was spent in J9--J10.

## 4. Annealed old-pair clock and honest tail cost

HAC sections 4--5 apply to this SAME old pair. Set

    B0=beta_0 log(1/h), 0<beta_0<b_*/sigma,
    4L<B0<=H, h=T-t,

and let E be the entire packet J7. Its complement consists of
the large-score packet and failed native-compression packet.
The exact pair marginals are bounded by 2K_N mu, CFC supplies
the actual covariance moments, and HAC proves for any fixed chi

    E int_(E^c) kappa^sigma(1+|score_0|+|score_1|)^chi dPi_N
       <=(C/h)[exp(-cR^2)+exp(-c h^(-nu0))],
    nu0=1/sigma-beta_0/b_*>0.                          (J11)

For any clock multiplier C0 and any desired fraction epsilon of
the constant floor aB_N, choose R>=1 with

    R^(sigma+chi)=c epsilon a(B0-4L)/(C0 L).

Then J10--J11 give

    C0 E int kappa^sigma(1+|score_0|+|score_1|)^chi dPi_N
       <=epsilon a E B_N
          +(C/h)exp[-c_(epsilon,C0,L)(log(1/h))^(2/(sigma+chi))]
          +(C/h)exp[-c h^(-nu0)].                     (J12)

The age restrictions and the actual source/observer correlations
are exactly those in HAC. For chi=0 the first tail has exponent
2/sigma; for chi=sigma it has exponent 1/sigma. Those powers are
not interchangeable, and the absolute tail is not automatically
smaller than an Osgood lower bound.

## 5. Scope of the additional reserve

J12 is a second genuine way to price an OLD hinge-pair clock:
it uses the physical joint floor and preserves the entire retained
height-curvature source. HAC instead uses that source and leaves
the joint floor untouched. One may allocate disjoint fractions if
a later complete-current comparison calls for both resources.

This does not assert that the actual covariance-copy gain has the
old-pair clock J12, nor that the source-dependent controlled-row
term is bounded by it. A receiving-covariance pair or a shifted
decision must still be transferred by an exact identity. The
unpaid combination in HCC remains the complete-current gate.
