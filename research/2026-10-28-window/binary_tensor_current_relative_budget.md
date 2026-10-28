# A relative matrix budget for the exact color covariance current

Date: 2026-10-28. Author: `/root/mixed_current`.
Status: exact algebraic auxiliary estimate and a closing-attempt identity.
It improves the metric in which the current is paid, but does not close the
remaining Hessian term or the target.

Input: TFS6 in `tagged_full_support_dense_covariance_degeneracy.md`, source
`4485189182ba4780faeb435e6d169f94bf32ab90`, and the bounded weighted kinetic
moment currents from PSH/CAO. This note tests the actual positive-tensor
structure of that current, rather than replacing it by an arbitrary forcing.

## BTC1. Posterior matrix notation

Let p be the density of an observation, I in {0,1} the exact initial color,
and h=P(I=1|observation). The observation can be a positive spatial convolution
with physical time retained, or a smooth spacetime convolution in an interior
patch. Put

    S(V)=exp(-|V|^2)(1,V) tensor (1,V),
    M=p E[S|observation],
    M_i=p E[1_(I=i) S|observation],
    C=M_1-hM,         M=M_0+M_1.                             (BTC1.1)

The matrix S is positive semidefinite and has a structural bounded trace.
Let B denote the bounded vector of true weighted generator sources, and put

    H=p E[B|observation],
    H_i=p E[1_(I=i)B|observation],
    R=H_1-hH.                                               (BTC1.2)

For the actual convolved currents, Div M=H and Div M_i=H_i. In particular

    M grad h + Div C = R                                    (BTC1.3)

as a vector equation wherever the observation is smooth in all spacetime
variables. With only spatial smoothing this identity remains distributional.

## BTC2. A coercivity-adapted current estimate with no inverse eigenvalue loss

Since 0<=M_1<=M, one has

    -hM<=C<=(1-h)M.                                         (BTC2.1)

More substantially,

    C M^(-1) C <= (1-h)^2 M_1+h^2 M_0.                      (BTC2.2)

Proof: set K=M^(-1/2)M_1M^(-1/2). Then 0<=K<=I, hence K^2<=K and
M_1M^(-1)M_1<=M_1. Expanding C M^(-1)C gives

    M_1M^(-1)M_1-2hM_1+h^2M
       <=(1-2h)M_1+h^2M
        =(1-h)^2M_1+h^2M_0.

This proof also works with the Moore--Penrose inverse when M is singular:
M_0,M_1 and C vanish on ker M, so one restricts to its range. For the positive
Gaussian observations in TFS, M is positive definite at positive times.

Taking traces and using the bounded trace of S gives

    tr(C M^(-1) C)
       <=p E[(I-h)^2 tr S|observation]
       <=C_* p h(1-h).                                     (BTC2.3)

Thus, with R_label=int p h(1-h),

    int tr(C M^(-1) C)<=C_* R_label.                        (BTC2.4)

The smallest eigenvalue of M does NOT occur on the right. This is stronger
than estimating |C| and then multiplying by an inverse ellipticity constant.
For any symmetric matrix field Q and nonnegative cutoff eta, weighted Cauchy
therefore gives

    |int eta C:Q|
       <=(C_* int eta p h(1-h))^(1/2)
                    (int eta tr(Q M Q))^(1/2).              (BTC2.5)

The source satisfies the exact binary covariance formula

    R=p h(1-h)(E[B|I=1,obs]-E[B|I=0,obs]),

so |R|<=2||B||_infinity p h(1-h). Unlike the tensor estimate, this source
bound uses boundedness rather than positivity.

## BTC3. The exact binary entropy identity retains a Hessian term

Work after a positive smooth spacetime convolution inside the physical-time
interior, so M,M_i,H,H_i,h are smooth and 0<h<1 on the compact support of
a test cutoff eta. This is only an analytic observation operation, not a
replacement process. Set

    ell=log[h/(1-h)].

Testing Div M_i=H_i against eta grad log h_i, with h_1=h and h_0=1-h,
and summing gives the exact identity

    int eta (grad h)^T M grad h/[h(1-h)]
      =int eta C:D^2 ell
          +int eta R.dot grad ell
          +int (C grad eta).dot grad ell.                   (BTC3.1)

The calculation uses

    sum_i h_i D^2 log h_i
                     =-grad h tensor grad h/[h(1-h)],
    sum_i h_i grad log h_i=0,
    C_1=C, C_0=-C,           R_1=R, R_0=-R.

There is no omitted source, boundary term, or inverse-eigenvalue factor.
Formula (BTC2.5) pays the first right-hand term by

    (C_* int eta p h(1-h))^(1/2)
             (int eta tr(D^2 ell M D^2 ell))^(1/2).          (BTC3.2)

This isolates the exact remaining analytic quantity: a weighted Hessian of
the posterior log odds. The left side of (BTC3.1) is only a first-derivative
energy. No bound for the Hessian term by that energy and a structural
multiple of R_label is proved here.

The identity is consistent with (BTC1.3): integrating the first and third
terms on the right by parts replaces them by
`-int eta Div C.dot grad ell`, and then (BTC1.3) returns the left side.
Thus positivity of the left side alone is not a new coercive estimate. A
closure must use more structure of the actual law or of the observation to
control the Hessian term, rather than merely restating this identity.

## BTC4. What the present estimates do and do not buy

TFS supplies positive fixed-noise matrices, but its available uniform lower
eigenvalue can decay like exp(-C r^(-2sigma/(2-sigma))). Paying C in the
relative metric (BTC2.4) avoids introducing this very bad factor at that
particular step. This is the genuine gain of the tensor calculation.

It still does not turn LSP's small label-risk bound into a vanishing entropy
right side. Spatial observation differentiation costs inverse powers of r,
and smooth spacetime observation requires an additional temporal trace
budget. Neither is supplied by R_label alone. WVP's cubic velocity-variance
commutator also gives no estimate for the log-odds Hessian in (BTC3.2).

The next executable possibility is a kinetic observation identity that
cancels or bounds (BTC3.2) using full original-jump color energy and the
actual generator source. An estimate which simply assumes a uniform
ellipticity lower bound for the unsmoothed conditional matrix would return
to CAO's unresolved premise.
